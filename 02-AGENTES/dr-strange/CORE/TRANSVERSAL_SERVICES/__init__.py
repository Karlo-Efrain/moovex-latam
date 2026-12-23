"""Servicios transversales CORE v1 de DR-STRANGE."""
from .core_services import estado_general, generar_reporte_markdown, correlacion_cripto  # noqa: F401

__all__ = ["estado_general", "generar_reporte_markdown", "correlacion_cripto"]
