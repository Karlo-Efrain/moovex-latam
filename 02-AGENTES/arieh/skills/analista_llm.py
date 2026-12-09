import urllib.request, json, os
import urllib.error
from datetime import datetime
from skills import financial_intelligence

import sys as _sys
_sys.path.insert(0, '/home/opc/moovex-latam-v3/02-AGENTES/arieh')

def _get_memoria():
    try:
        from memoria.poder_embeddings import PoderEmbeddings
        return PoderEmbeddings('arieh')
    except Exception as e:
        print(f"[memoria-arieh] no disponible: {e}", flush=True)
        return None

def _leer_api_key():
    # 1. Intentar desde variable de entorno
    key = os.environ.get("OPENROUTER_API_KEY", "")
    if key:
        return key.strip()
    # 2. Fallback: leer directamente del archivo .env
    try:
        with open("/etc/moovex/arieh.env", "r") as f:
            for line in f:
                if line.startswith("OPENROUTER_API_KEY="):
                    return line.split("=", 1)[1].strip().strip("\"'")
    except Exception:
        pass
    return ""

def analizar(*args, **kwargs) -> dict:
    try:
        raw = args[0] if args else kwargs
        params = raw.get("params") if isinstance(raw, dict) and "params" in raw else raw
        asset = params.get("asset", "BTCUSDT").upper()
        timeframe = params.get("timeframe", "4h")
        capital = float(params.get("capital", 10000))

        # 1. Obtener el analisis cuantitativo
        analysis_res = financial_intelligence.analizar(params)
        if analysis_res.get("status") != "ok":
            return {"status": "error", "detail": "Fallo el analisis financiero base."}
        data = analysis_res["data"]

        # 2. Construir el Prompt
        prompt = f"""Eres un analista financiero institucional de MOOVEX LATAM.
Redacta un reporte breve, profesional y accionable en espanol sobre el activo {asset}.
Usa los siguientes datos de analisis:
- Regimen de mercado: {data['market_regime']}
- RSI: {data['technical_assessment']['rsi']}
- Zona de Fibonacci: {data['structure_assessment']['zona']}
- Riesgo de Ballenas (Funding): {data.get('smart_money_assessment', {}).get('riesgo_ballenas', 'N/A')}
- Backtest (Win Rate): {data.get('quantitative_assessment', {}).get('win_rate_pct', 'N/A')}%
- Veredicto Oficial: {data['verdict']}
- Razon: {data['reasoning_summary']}
- Precio actual: {data['technical_assessment']['price']}
- Stop Loss sugerido: {data['risk_assessment']['stop_loss']}
- Take Profit sugerido: {data['risk_assessment']['take_profit']}

Instrucciones: Escribe 2 parrafos. El primero debe explicar el contexto tecnico y estructural.
El segundo debe ser la recomendacion operativa (entrada, stop loss, take profit) y el veredicto.
No uses formatos markdown complejos, solo texto plano."""

        # 3. Leer API Key de OpenRouter
        # Fase 7: recall de memoria semántica antes de OpenRouter
        memoria = _get_memoria()
        if memoria:
            try:
                recuerdos = memoria.recall(asset, limit=3, threshold=0.3)
                if recuerdos:
                    contexto_mem = "\n\nHistorial de analisis previos del activo:\n" + "\n".join(
                        "- " + r["content"] for r in recuerdos
                    )
                    prompt += contexto_mem
                    print(f"[memoria-arieh] recall OK: {len(recuerdos)} recuerdos", flush=True)
            except Exception as e:
                print(f"[memoria-arieh] recall fallo: {e}", flush=True)

        api_key = _leer_api_key()
        if not api_key:
            return {"status": "error", "detail": "API Key de OpenRouter no encontrada en el servidor."}

        # 4. Llamar a la API de OpenRouter (Modelo gratuito Llama 3)
        url = "https://openrouter.ai/api/v1/chat/completions"
        headers = {
            "Content-Type": "application/json",
            "Authorization": f"Bearer {api_key}"
        }

        # Lista de modelos gratuitos de respaldo (solo variantes :free)
        free_models = [
            "google/gemma-4-26b-a4b-it:free",
            "google/gemma-4-31b-it:free",
            "baidu/ernie-5.5-flash-preview:free",
            "inclusionai/ling-3.2-flash:free",
            "nvidia/nemotron-3.5-super-vl:free"
        ]

        last_error = None
        for model_id in free_models:
            payload = {
                "model": model_id,
                "messages": [{"role": "user", "content": prompt}],
                "temperature": 0.3
            }
            req = urllib.request.Request(url, data=json.dumps(payload).encode("utf-8"), headers=headers, method="POST")
            try:
                with urllib.request.urlopen(req, timeout=30) as resp:
                    result = json.loads(resp.read().decode("utf-8"))
                    reporte_texto = result["choices"][0]["message"]["content"]
                    if memoria:
                        try:
                            memoria.remember(
                                f"Analisis {asset} ({timeframe}): {data['verdict']} — {reporte_texto[:500]}",
                                {"tipo": "analisis", "asset": asset, "timeframe": timeframe,
                                 "veredicto": data["verdict"], "modelo": model_id,
                                 "fecha": datetime.utcnow().isoformat()}
                            )
                            print(f"[memoria-arieh] guardado analisis {asset}", flush=True)
                        except Exception as e:
                            print(f"[memoria-arieh] remember fallo: {e}", flush=True)

                    return {"status": "ok", "data": {
                        "asset": asset,
                        "reporte": reporte_texto,
                        "veredicto_tecnico": data["verdict"],
                        "modelo_usado": model_id
                    }}
            except urllib.error.HTTPError as e:
                error_body = e.read().decode("utf-8", "ignore")
                last_error = f"Error HTTP {e.code} en {model_id}: {error_body}"
                # Si es 429 o 404, probamos el siguiente modelo; si es otro error, podemos salir
                continue
            except Exception as api_err:
                last_error = f"Error en {model_id}: {str(api_err)}"
                continue

        return {"status": "error", "detail": f"Todos los modelos gratuitos fallaron. Último error: {last_error}"}

    except Exception as e:
        return {"status": "error", "detail": str(e)}
