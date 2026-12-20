import json
"""MOOVEX Router - OpenAI-compatible con auth, fallback y health real."""

import os
import time
from fastapi import FastAPI, Request, HTTPException
from fastapi.responses import JSONResponse

from security import check_auth
from logging_config import log
from routing import execute, pick_provider_for, model_ids_for, fallback_order
from health import provider_status
from providers import provider_configured

PORT = int(os.getenv("ROUTER_PORT", "8000"))
BIND = os.getenv("ROUTER_BIND", "127.0.0.1")
START = time.time()

app = FastAPI(title="MOOVEX Router", version="1.1.0")


def _require_auth(request: Request):
    if not check_auth(request):
        log("auth.denied", ip=request.client.host if request.client else "-")
        raise HTTPException(status_code=401, detail="unauthorized")


@app.get("/health")
def health():
    return {
        "status": "ok",
        "service": "moovex-router",
        "version": "1.1.0",
        "port": PORT,
        "uptime_s": int(time.time() - START),
        "providers": provider_status(),
    }


@app.get("/v1/models")
def list_models(request: Request):
    _require_auth(request)
    from routing import registry
    models = list(registry().get("models", {}).keys())
    return {
        "object": "list",
        "data": [{"id": m, "object": "model", "owned_by": "moovex-router"} for m in models],
    }


@app.post("/v1/chat/completions")
@app.post("/chat/completions")
async def chat_completions(request: Request):
    _require_auth(request)

    try:
        body = await request.json()
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"bad json: {e}")

    logical_model = body.get("model", "")
    if not logical_model:
        logical_model = "deepseek-flash"
        body["model"] = logical_model

    if not model_ids_for(logical_model):
        raise HTTPException(
            status_code=400,
            detail=f"unknown model: {logical_model}. available: {list(model_ids_for('deepseek-flash').keys())}",
        )

    t0 = time.time()
    ok, status, data, trace = execute(logical_model, body)
    elapsed = int((time.time() - t0) * 1000)

    log(
        "chat",
        model=logical_model,
        ok=ok,
        status=status,
        ms=elapsed,
        attempts=len(trace),
        final_provider=trace[-1]["provider"] if trace else None,
    )

    if not ok:
        return JSONResponse(status_code=status, content=data)

    # Si cliente pidio streaming, envolver como SSE
    wants_stream = bool(body.get("stream", False))
    if wants_stream:
        from fastapi.responses import StreamingResponse
        choice = (data.get("choices") or [{}])[0]
        msg = choice.get("message") or {}
        content = msg.get("content") or ""
        fr = choice.get("finish_reason", "stop")
        cid = data.get("id", "chatcmpl-" + str(int(time.time())))
        cmodel = data.get("model", logical_model)
        ccreated = data.get("created", int(time.time()))
        delta = {"role": "assistant", "content": content}
        tool_calls = msg.get("tool_calls")
        if tool_calls:
            delta_tc = []
            for i, tc in enumerate(tool_calls):
                fn = tc.get("function") or {}
                delta_tc.append({
                    "index": i,
                    "id": tc.get("id") or ("call_" + str(i)),
                    "type": tc.get("type", "function"),
                    "function": {
                        "name": fn.get("name", ""),
                        "arguments": fn.get("arguments", "")
                    }
                })
            delta["tool_calls"] = delta_tc
            fr = "tool_calls"
        c1 = {"id": cid, "object": "chat.completion.chunk", "created": ccreated, "model": cmodel,
              "choices": [{"index": 0, "delta": delta, "finish_reason": None}]}
        c2 = {"id": cid, "object": "chat.completion.chunk", "created": ccreated, "model": cmodel,
              "choices": [{"index": 0, "delta": {}, "finish_reason": fr}]}
        async def gen():
            yield f"data: {json.dumps(c1)}\n\n"
            yield f"data: {json.dumps(c2)}\n\n"
            yield "data: [DONE]\n\n"
        return StreamingResponse(gen(), media_type="text/event-stream")

    return JSONResponse(status_code=status, content=data)




def _anth_to_openai(body: dict) -> dict:
    out = {"messages": [], "max_tokens": body.get("max_tokens", 1000)}
    sys_p = body.get("system")
    if sys_p:
        out["messages"].append({"role": "system", "content": sys_p})
    for m in body.get("messages", []):
        role = m.get("role", "user")
        c = m.get("content", "")
        if isinstance(c, list):
            parts = []
            for b in c:
                if isinstance(b, dict) and b.get("type") == "text":
                    parts.append(b.get("text", ""))
            c = "\n".join(parts)
        out["messages"].append({"role": role, "content": c})
    for k in ("temperature", "top_p", "stream"):
        if k in body:
            out[k] = body[k]
    if "stop_sequences" in body:
        out["stop"] = body["stop_sequences"]
    return out


def _openai_to_anth(oai: dict, model: str) -> dict:
    choices = oai.get("choices", [])
    content = ""
    fr = "stop"
    if choices:
        msg = choices[0].get("message", {})
        content = msg.get("content") or ""
        fr = choices[0].get("finish_reason") or "stop"
    stop_reason = {"stop": "end_turn", "length": "max_tokens", "content_filter": "end_turn"}.get(fr, "end_turn")
    u = oai.get("usage", {})
    return {
        "id": oai.get("id", "msg_" + str(int(time.time()))),
        "type": "message",
        "role": "assistant",
        "model": model,
        "content": [{"type": "text", "text": content}],
        "stop_reason": stop_reason,
        "stop_sequence": None,
        "usage": {
            "input_tokens": u.get("prompt_tokens", 0),
            "output_tokens": u.get("completion_tokens", 0),
        },
    }


@app.post("/v1/messages")
async def messages(request: Request):
    _require_auth(request)
    try:
        body = await request.json()
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"bad json: {e}")

    model = body.get("model", "deepseek-flash")
    if not model_ids_for(model):
        model = "deepseek-flash"

    oai_body = _anth_to_openai(body)
    t0 = time.time()
    ok, status, data, trace = execute(model, oai_body)
    ms = int((time.time() - t0) * 1000)

    log("messages", model=model, ok=ok, status=status, ms=ms,
        attempts=len(trace), final_provider=trace[-1]["provider"] if trace else None)

    if not ok:
        return JSONResponse(status_code=status, content={"type": "error", "error": data})

    return JSONResponse(content=_openai_to_anth(data, model))

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host=BIND, port=PORT)
