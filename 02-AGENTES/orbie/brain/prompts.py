"""Prompts de O.R.B.I.E. — centralizados."""

VERIFY_BOOK_SIMPLE = """Revisa este fragmento de libro. Busca SOLO:
1. Errores ortograficos o gramaticales notorios
2. Inconsistencias de formato obvias

Devuelve JSON:
{{
  "issues": [{{"tipo": "...", "descripcion": "...", "fragmento": "..."}}],
  "summary": "...",
  "quality_score": 0.0
}}

Fragmento:
{chunk}"""

VERIFY_BOOK_DEEP = """Analiza este fragmento de libro en profundidad. Busca:
1. Contradicciones internas (personajes, fechas, hechos)
2. Errores ortograficos o gramaticales
3. Inconsistencias de estilo o tono
4. Problemas de coherencia narrativa

Devuelve JSON:
{{
  "issues": [{{"tipo": "...", "descripcion": "...", "fragmento": "..."}}],
  "summary": "...",
  "quality_score": 0.0
}}

Fragmento:
{chunk}"""
