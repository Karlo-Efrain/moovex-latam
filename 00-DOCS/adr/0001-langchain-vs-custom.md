# ADR 0001 — LangChain vs. framework propio

## Estado
Propuesto

## Contexto
MOOVEX LATAM v3 usa un framework propio de agentes (Orbie + Arieh + Sasha + Neoh + MoovNet) con orquestación HTTP entre procesos y `llm_client.py` compartido.

## Decisión
Mantener el framework propio. Justificación:
- Orquestación simple (HTTP + systemd) suficiente para 4 agentes.
- LangChain agrega dependencias y complejidad no justificada.
- La migración requeriría reescribir los 261 poderes.

## Consecuencias
- Positivas: menos dependencias, control total, más ligero en ARM.
- Negativas: sin tracing estructurado, sin grafos de estado, sin checkpointing.

## Alternativa evaluada
LangGraph para tracing + grafos de estado. Descartado por ahora.
