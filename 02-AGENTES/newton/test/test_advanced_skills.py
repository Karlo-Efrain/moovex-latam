"""Pruebas de las 5 skills deterministas avanzadas de Newton."""
from __future__ import annotations

import json
from pathlib import Path

from poderes import _llm_comun as C
from poderes import poder_avanzado as A
from poderes import listar


def _wf(tmp, wid, tareas, objetivo="Objetivo verificable"):
    d = tmp / "workflow_management"; d.mkdir(parents=True, exist_ok=True)
    (d / (wid + ".json")).write_text(json.dumps({"workflow_id": wid, "objetivo": objetivo,
                                                  "tareas": tareas}, ensure_ascii=False), encoding="utf-8")


def test_evaluar_plan_bueno_y_malo(tmp_path, monkeypatch):
    monkeypatch.setattr(C, "DATA_DIR", tmp_path)
    _wf(tmp_path, "wf-good", [
        {"task_id": "T1", "objetivo": "Analizar", "estado": "ready", "agente": "einstein", "dependencias": []},
        {"task_id": "T2", "objetivo": "Verificar", "estado": "pending", "agente": "sherlock-holmes", "dependencias": ["T1"]},
    ])
    r = A.evaluar_calidad_plan({"workflow_id": "wf-good"})
    assert r["status"] == "ok" and r["data"]["score"] == 100 and r["data"]["grado"] == "A"
    malo = {"objetivo": "", "tareas": [{"task_id": "T1"}, {"task_id": "T1"}]}
    r = A.evaluar_calidad_plan({"workflow": malo})
    assert r["status"] == "ok" and r["data"]["score"] < 75 and r["data"]["problemas"]


def test_optimizar_ruta_critica(tmp_path, monkeypatch):
    monkeypatch.setattr(C, "DATA_DIR", tmp_path)
    _wf(tmp_path, "wf-cp", [
        {"task_id": "A", "dependencias": [], "agente": "einstein"},
        {"task_id": "B", "dependencias": ["A"], "agente": "einstein"},
        {"task_id": "C", "dependencias": ["A"], "agente": "sherlock-holmes"},
        {"task_id": "D", "dependencias": ["B", "C"], "agente": "einstein"},
    ])
    r = A.optimizar_ruta_critica({"workflow_id": "wf-cp", "duracion_por_tarea": {
        "A": 3, "B": 2, "C": 4, "D": 1}})
    assert r["status"] == "ok"
    d = r["data"]
    assert d["ruta_critica"] == ["A", "C", "D"]
    assert d["duracion_estimada_s"] == 8.0
    assert d["max_paralelismo"] == 2


def test_recomendar_ruta_usa_carga_actual(tmp_path, monkeypatch):
    monkeypatch.setattr(C, "DATA_DIR", tmp_path)
    _wf(tmp_path, "wf-load", [
        {"task_id": "A", "estado": "ready", "agente": "sherlock-holmes"},
        {"task_id": "B", "estado": "ready", "agente": "sherlock-holmes"},
    ])
    fake = [
        {"nombre": "sherlock-holmes", "estado": "available", "skills": ["root_cause_investigation"],
         "capacidades": ["investigar"]},
        {"nombre": "dr-strange", "estado": "available", "skills": ["root_cause_investigation"],
         "capacidades": ["ejecutar_skill"]},
    ]
    monkeypatch.setattr(A, "descubrir_cerebros", lambda: fake)
    r = A.recomendar_ruta_por_carga({"requisito": "root cause investigation"})
    assert r["status"] == "ok"
    c = r["data"]["candidatos"]
    assert r["data"]["recomendado"] == "dr-strange"
    assert next(x for x in c if x["nombre"] == "sherlock-holmes")["carga_activa"] == 2
    assert c[0]["score_total"] > c[1]["score_total"]


def test_planificar_recuperacion_no_modifica_estado(tmp_path, monkeypatch):
    monkeypatch.setattr(C, "DATA_DIR", tmp_path)
    _wf(tmp_path, "wf-fail", [
        {"task_id": "T1", "estado": "done", "dependencias": []},
        {"task_id": "T2", "estado": "failed", "dependencias": ["T1"]},
        {"task_id": "T3", "estado": "failed", "dependencias": ["T2"]},
    ])
    before = (tmp_path / "workflow_management" / "wf-fail.json").read_text()
    r = A.planificar_recuperacion({"workflow_id": "wf-fail"})
    assert r["status"] == "ok" and r["data"]["necesita_recuperacion"] is True
    assert [a["task_id"] for a in r["data"]["acciones_propuestas"]] == ["T2"]
    assert r["data"]["en_espera"][0]["task_id"] == "T3"
    assert (tmp_path / "workflow_management" / "wf-fail.json").read_text() == before


def test_poderes_avanzados_registrados():
    ps = set(listar())
    assert {"evaluar_plan", "optimizar_ruta_critica", "recomendar_ruta",
            "recuperar_workflow", "diagnosticar_errores"} <= ps
