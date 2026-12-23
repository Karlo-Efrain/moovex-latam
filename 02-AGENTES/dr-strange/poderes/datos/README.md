# Conectores de datos — Dr-Strange

Diez conectores de solo lectura agrupados en `poderes/datos/`. Se registran en
`poderes/__init__.py` como poderes `datos_*` (20 poderes totales con base e histórico).

| Poder | Fuente | Archivo |
|---|---|---|
| `datos_tradingview` | TradingView público | `poder_datos_tradingview.py` |
| `datos_coingecko` | CoinGecko API v3 | `poder_datos_coingecko.py` |
| `datos_binance` | Binance público | `poder_datos_binance.py` |
| `datos_coinbase` | Coinbase Exchange público | `poder_datos_coinbase.py` |
| `datos_treasury` | U.S. Treasury | `poder_datos_treasury.py` |
| `datos_sec` | SEC EDGAR | `poder_datos_sec.py` |
| `datos_kraken` | Kraken público | `poder_datos_kraken.py` |
| `datos_cftc` | CFTC Commitments of Traders | `poder_datos_cftc.py` |
| `datos_defillama` | DefiLlama | `poder_datos_defillama.py` |
| `datos_worldbank` | World Bank Indicators | `poder_datos_worldbank.py` |
| `datos_coinmetrics` | Coin Metrics Community | `poder_datos_coinmetrics.py` |
| `datos_red_bitcoin` | mempool.space + Blockstream | `poder_datos_red_bitcoin.py` |
| `datos_dexscreener` | DexScreener | `poder_datos_dexscreener.py` |

`poder_ejecutar_skill.py` (en `poderes/`) importa estos modulos para enriquecer
GLOBAL MARKET MONITOR con `simbolos`, `cripto_ids`, `simbolos_binance`,
`productos_coinbase` y `fuentes_extra`. Todos son de solo lectura y ninguno usa
contraseñas de cuentas.

### Nuevos en la ronda GMM

- `poder_datos_coinmarketcap.py` — CoinMarketCap Keyless API: precios, listado, global, miedo/codicia, altseason, CMC100; fallback de CoinGecko.
