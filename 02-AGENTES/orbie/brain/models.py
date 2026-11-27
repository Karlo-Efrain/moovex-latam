"""Modelos que usa O.R.B.I.E. — solo DeepSeek."""
import os

DEEPSEEK_URL = "https://api.deepseek.com/v1/chat/completions"
DEEPSEEK_MODEL = os.environ.get("ORBIE_DEEPSEEK_MODEL", "deepseek-flash")
DEEPSEEK_KEY_ENV = "DEEPSEEK_API_KEY"
