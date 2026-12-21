# Arquitectura de DR-STRANGE

## Capas

```
EINSTEIN (gobernanza y autorización)
        │
DR-STRANGE (14 fundamentos · skills · servicios)
        │
CAPA DE DATOS E INTEGRACIONES
(Mercados · Exchanges · Brokers · Blockchain · Bancos centrales · APIs · Datos históricos)
```

## Los 14 fundamentos

| ID | Fundamento | Skills |
|----|-----------|--------|
| DRS-01 | Global Financial Intelligence | 6 |
| DRS-02 | Macroeconomic Intelligence | 9 |
| DRS-03 | Institutional Intelligence | 9 |
| DRS-04 | Portfolio Management | 10 |
| DRS-05 | Trading Strategies | 12 |
| DRS-06 | Opportunity & Threat Intelligence | 9 |
| DRS-07 | Scenario Intelligence | 14 |
| DRS-08 | Risk Management | 14 |
| DRS-09 | Asset & Market Intelligence | 12 |
| DRS-10 | Quantitative Intelligence | 12 |
| DRS-11 | Market Microstructure | 14 |
| DRS-12 | Geopolitical Intelligence | 10 |
| DRS-13 | Financial Audit | 11 |
| DRS-14 | Investment Decision Intelligence | 10 |

## Servicios transversales

Financial Memory · Knowledge Engine · Data Quality Engine · Reasoning Engine ·
Correlation Engine · Alert Engine · Decision Logger · Model Registry ·
Skill Registry · Audit Engine · Security Engine · Report Engine

## Reglas

- Los 14 fundamentos son **pilares permanentes**; los skills pueden evolucionar.
- Cada skill: `SKILL.json` + `SKILL.md` en `FOUNDATIONS/<DRS-XX>/skills/<ID>_<slug>/`.
- `real_execution: false` por defecto: solo análisis y simulación.
- Credenciales fuera de la memoria (gestor seguro de secretos).
- Toda recomendación declara alternativas, evidencias, limitaciones e incertidumbre.
