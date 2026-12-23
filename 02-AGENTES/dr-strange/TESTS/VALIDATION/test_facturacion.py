"""Pruebas de conciliacion de facturas reales contra costo tokenizado."""
from __future__ import annotations

from datetime import datetime, timezone

from fastapi.testclient import TestClient

import main
from motor import costos, facturacion


def _fecha():
    return datetime.now(timezone.utc).date().isoformat()


def _registrar_costo(proveedor="gemini", modelo="gemini-3.5-flash-lite"):
    p = costos.Presupuesto("req-factura-" + proveedor, usar_herramientas=False)
    p.registrar({"ok": True, "proveedor": proveedor, "modelo": modelo,
                 "usage": {"prompt_tokens": 1000, "completion_tokens": 500,
                           "total_tokens": 1500}})


def test_factura_dentro_de_tolerancia():
    _registrar_costo()
    out = facturacion.registrar_factura({
        "proveedor": "gemini", "periodo_desde": _fecha(), "periodo_hasta": _fecha(),
        "monto_usd": 0.00155, "identificador": "INV-PRUEBA-1", "actor": "operador",
    })
    c = out["conciliacion"]
    assert c["costo_tokenizado_usd"] == 0.00155
    assert c["monto_facturado_usd"] == 0.00155
    assert c["diferencia_usd"] == 0.0
    assert c["estado"] == "conciliada_dentro_de_tolerancia"
    assert c["llamadas"] == 1 and c["tokens"] == 1500
    assert c["llamadas_sin_tarifa"] == 0


def test_diferencia_material_y_eventos_sin_tarifa():
    _registrar_costo()
    out = facturacion.registrar_factura({
        "proveedor": "gemini", "periodo_desde": _fecha(), "periodo_hasta": _fecha(),
        "monto_usd": 0.01, "identificador": "INV-PRUEBA-2"})
    c = out["conciliacion"]
    assert c["diferencia_usd"] > 0
    assert c["diferencia_pct"] > 5
    assert c["estado"] == "diferencia_material"

    _registrar_costo("desconocido", "modelo-x")
    out = facturacion.registrar_factura({
        "proveedor": "desconocido", "periodo_desde": _fecha(), "periodo_hasta": _fecha(),
        "monto_usd": 0.0, "identificador": "INV-PRUEBA-3"})
    assert out["conciliacion"]["estado"] == "requiere_revision_por_sin_tarifa"
    assert out["conciliacion"]["llamadas_sin_tarifa"] == 1
    assert out["conciliacion"]["costo_tokenizado_usd"] == 0.0


def test_listar_y_endpoint_costos_incluye_facturacion():
    _registrar_costo()
    f = facturacion.registrar_factura({
        "proveedor": "gemini", "periodo_desde": _fecha(), "periodo_hasta": _fecha(),
        "monto_usd": 0.00155})
    assert any(x["factura_id"] == f["factura_id"] for x in facturacion.listar_facturas())
    r = TestClient(main.app).get("/costos")
    assert r.status_code == 200
    data = r.json()
    assert "facturacion" in data
    assert any(x["factura_id"] == f["factura_id"] for x in data["facturacion"]["facturas"])


def test_auth_poder_costos_requiere_operador(monkeypatch):
    monkeypatch.setenv("DR_STRANGE_OPERATOR_TOKEN", "operator-cost-token")
    monkeypatch.setenv("DR_STRANGE_HUMAN_REVIEWER_TOKEN", "human-cost-token")
    client = TestClient(main.app)
    body = {"nombre": "gestionar_costos", "args": {"accion": "listar_facturas"}}
    assert client.post("/invocar", json=body).status_code == 401
    assert client.post("/invocar", json=body, headers={
        "Authorization": "Bearer human-cost-token"}).status_code == 403
    r = client.post("/invocar", json=body, headers={
        "Authorization": "Bearer operator-cost-token"})
    assert r.status_code == 200 and r.json()["status"] == "ok"
    assert "facturas" in r.json()["data"]
    r = client.post("/invocar", json={
        "nombre": "gestionar_costos", "args": {"accion": "registrar_factura"}},
        headers={"Authorization": "Bearer operator-cost-token"})
    assert r.status_code == 200
    assert r.json()["error"]["code"] == "E_INVALID"
