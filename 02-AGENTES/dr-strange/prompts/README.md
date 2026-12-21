# Prompts de DR-STRANGE

Prompts que usan los poderes del cerebro. Se cargan desde aqui (no estan
hardcodeados en el codigo), para poder editarlos sin tocar Python.

| Archivo | Uso |
|---------|-----|
| `system_dr_strange.txt` | Prompt de sistema por defecto de `consultar_llm` |

## Como se cargan

`poderes/poder_consultar_llm.py` lee `prompts/system_dr_strange.txt`; si no
existe usa un texto por defecto embebido.
