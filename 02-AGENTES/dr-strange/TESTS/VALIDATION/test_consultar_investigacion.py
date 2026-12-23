"""Pruebas del poder consultar_investigacion."""
from __future__ import annotations

import json
from pathlib import Path

import pytest

import poderes
from poderes import poder_consultar_investigacion as modulo


def _ok(resp):
    assert resp["status"] == "ok", resp
    assert resp["cerebro"] == "dr-strange"
    return resp["data"]


def test_esta_registrado_como_poder():
    assert "consultar_investigacion" in poderes.listar()
    respuesta = poderes.invocar("consultar_investigacion", {})
    assert _ok(respuesta)["tipo"] == "indice_investigacion"


def test_indice_devuelve_hipotesis_estado_evidencia_y_restricciones():
    data = _ok(modulo.poder_consultar_investigacion({}))
    assert data["modo"] == "solo_lectura"
    assert "NO ES UN HECHO VALIDADO" in data["aviso_epistemico"]
    assert data["total"] >= 2
    ids = {x["id"] for x in data["items"]}
    assert "H-BTC-CICLO-2025-2028-001" in ids
    assert "H-BTC-VENTANAS-HORARIAS-001" in ids
    for item in data["items"]:
        assert item["estado"]
        assert item["estado_legible"]
        assert item["restricciones_uso"]["es_hecho_validado"] is False
        assert item["restricciones_uso"]["puede_usarse_como_hecho"] is False
        assert item["restricciones_uso"]["puede_usarse_como_regla"] is False
        assert item["restricciones_uso"]["puede_usarse_como_senal"] is False
        assert item["evidencia"] and item["evidencia"][0]["disponible"] is True


def test_obtener_hora_devuelve_estado_y_evidencia_completa():
    data = _ok(modulo.poder_consultar_investigacion({"id": "H-BTC-VENTANAS-HORARIAS-001"}))
    assert data["tipo"] == "ficha_investigacion"
    item = data["item"]
    assert item["estado"] == "in_validation"
    assert item["propietario_o_skill_responsable"] == "DRS-01-005"
    assert item["restricciones_uso"]["uso_operativo"] == "SOLO CONSULTA COMO HIPÓTESIS"
    ev = item["evidencia"][0]
    assert ev["disponible"] is True
    assert ev["datos"]["bars"] == 34854
    assert "H-BTC-VENTANAS-HORARIAS-001" in item["markdown"]


def test_obtener_ciclo_marca_refutacion_y_prohibicion():
    data = _ok(modulo.poder_consultar_investigacion({"id": "H-BTC-CICLO-2025-2028-001"}))
    item = data["item"]
    assert item["estado"] == "partially_refuted"
    assert item["restricciones_uso"]["uso_operativo"] == "PROHIBIDO"
    assert item["restricciones_uso"]["es_hecho_validado"] is False
    assert item["ficha_completa"]["decision"]["usable_for_bot"] is False
    assert any(c["validation_status"] == "refuted_so_far" for c in item["ficha_completa"]["hypothesis_claims"])


def test_filtros_por_estado_propietario_y_texto():
    d1 = _ok(modulo.poder_consultar_investigacion({"estado": "partially_refuted"}))
    assert [x["id"] for x in d1["items"]] == ["H-BTC-CICLO-2025-2028-001"]
    d2 = _ok(modulo.poder_consultar_investigacion({"propietario": "DRS-01-005"}))
    assert [x["id"] for x in d2["items"]] == ["H-BTC-VENTANAS-HORARIAS-001"]
    d3 = _ok(modulo.poder_consultar_investigacion({"q": "ventanas"}))
    assert d3["total"] == 1 and d3["items"][0]["id"] == "H-BTC-VENTANAS-HORARIAS-001"


@pytest.mark.parametrize("params", [None, {}, {"id": "NO-EXISTE"}, {"id": [1]}, {"q": 5}])
def test_parametros_y_no_encontrado(params):
    if params is None or params == {}:
        assert modulo.poder_consultar_investigacion(params)["status"] == "ok"
        return
    out = modulo.poder_consultar_investigacion(params)
    assert out["status"] == "error"
    assert out["error"]["code"] in ("E_INVALID", "E_NOT_FOUND")


def test_bloquea_traversal_fuera_de_research(tmp_path, monkeypatch):
    root = tmp_path / "RESEARCH"
    root.mkdir()
    (tmp_path / "secreto.md").write_text("no debe leerse", encoding="utf-8")
    (root / "INDEX.json").write_text(
        json.dumps(
            {
                "schema_version": 1,
                "items": [{"id": "X", "path": "../secreto.md"}],
            }
        ),
        encoding="utf-8",
    )
    monkeypatch.setattr(modulo, "RESEARCH_DIR", root)
    out = modulo.poder_consultar_investigacion({"id": "X"})
    assert out["status"] == "error"
    assert out["error"]["code"] == "E_DATA"
    assert "fuera de RESEARCH" in out["error"]["detail"]


def test_indice_inexistente_falla_cerrado(tmp_path, monkeypatch):
    monkeypatch.setattr(modulo, "RESEARCH_DIR", tmp_path / "no-existe")
    out = modulo.poder_consultar_investigacion({})
    assert out["status"] == "error"
    assert out["error"]["code"] == "E_DATA"
    assert "INDEX.json" in out["error"]["detail"]
