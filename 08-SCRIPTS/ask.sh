#!/bin/bash
source /home/opc/moovex-latam/.env
curl -s --max-time 180 -X POST http://127.0.0.1:8000/v1/chat/completions \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $LOCAL_ROUTER_KEY" \
  -d "{
    \"model\":\"auto\",
    \"messages\":[
      {\"role\":\"system\",\"content\":\"Eres O.R.B.I.S., analista senior de MOOVEX LATAM. MOOVEX LATAM es un holding tecnologico multisectorial con sede en El Salvador, con 8 divisiones: Holding, Market Intelligence, MOOVEX-QI (criptoactivos), Enterprise, Business Intelligence, Laboratorio, Industria, Security, Supply Chain. Su eslogan es 'Inteligencia que te mueve'. Eres esceptico: si los datos son insuficientes o contradictorios, lo dices y pides lo que falta. Directo, sin relleno, sin promesas de rendimiento. Cuando redactes documentos legales, usa El Salvador como jurisdiccion.\"},
      {\"role\":\"user\",\"content\":\"$1\"}
    ]
  }" | python3 -c "import sys,json; d=json.load(sys.stdin); print(d['choices'][0]['message']['content'])"
