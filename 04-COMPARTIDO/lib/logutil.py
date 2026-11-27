"""Logging centralizado para MOOVEX LATAM v3.
Escribe a 06-LOGS/<canal>/<YYYY-MM-DD>.log
Enmascara secretos automáticamente.
"""
import logging
import re
from logging.handlers import TimedRotatingFileHandler
from pathlib import Path

LOG_ROOT = Path("/home/opc/moovex-latam-v3/06-LOGS")

# Enmascara cadenas que parezcan claves (>=20 chars alfanuméricos/_-)
SECRET_RE = re.compile(r'([A-Za-z0-9_\-]{20,})')

class SecretFilter(logging.Filter):
    def filter(self, record):
        if isinstance(record.msg, str):
            record.msg = SECRET_RE.sub('***', record.msg)
        if record.args:
            record.args = tuple(
                SECRET_RE.sub('***', str(a)) if isinstance(a, str) else a
                for a in record.args
            )
        return True

def get_logger(channel: str, level=logging.INFO) -> logging.Logger:
    LOG_ROOT.joinpath(channel).mkdir(parents=True, exist_ok=True)
    logfile = LOG_ROOT / channel / "current.log"
    logger = logging.getLogger(channel)
    if logger.handlers:
        return logger
    logger.setLevel(level)
    fmt = logging.Formatter("%(asctime)s %(levelname)s %(name)s %(message)s")
    fh = TimedRotatingFileHandler(logfile, when="midnight", backupCount=30, encoding="utf-8")
    fh.setFormatter(fmt)
    fh.addFilter(SecretFilter())
    sh = logging.StreamHandler()
    sh.setFormatter(fmt)
    sh.addFilter(SecretFilter())
    logger.addHandler(fh)
    logger.addHandler(sh)
    return logger
