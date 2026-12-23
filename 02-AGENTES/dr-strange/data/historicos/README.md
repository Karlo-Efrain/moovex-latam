# Históricos de activos — Dr-Strange

Carpeta canónica de datos históricos de activos del cerebro financiero. Creada el 2026-12-22.

```text
data/historicos/
├── index.json
├── cripto/             BTCUSDT, ETHUSDT — velas diarias Binance (500 días)
├── forex/              USD/EUR — referencia diaria Frankfurter/BCE
├── renta_fija/         curva del Tesoro EEUU 2024–2026
├── posicionamiento/    CFTC COT histórico del oro
├── macro/              PIB de EEUU anual (Banco Mundial)
└── fundamentales/      ingresos anuales de Apple (SEC XBRL)
```

Cada archivo JSON usa `schema: moovex.dr-strange.historic-series.v1` e incluye
`source`, `fetched_at`, `frequency`, `unit`, `rows` y `data`; `index.json`
resume la cobertura y fechas de cada serie.

Son **datos históricos públicos, no stream en tiempo real**. No sustituyen los
conectores de mercado activos ni constituyen recomendación de inversión. No
contienen credenciales ni datos privados de cuentas.

## Actualizacion

`actualizar.py` refresca las 7 series y el indice; el servicio `moovex-dr-strange-historicos.service` lo ejecuta diariamente a las 06:20 CST. El poder `historico_activos` las consulta.
