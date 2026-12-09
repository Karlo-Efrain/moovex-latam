"""design_svg - skill de arieh (H2).
Genera SVG determinista (sin llamar a un LLM): rapido, barato y seguro.
Tipos: bar_chart | card | badge.
"""
import re
from xml.sax.saxutils import escape

SKILL = "design_svg"
MAX_ITEMS = 50
HEX_RE = re.compile(r"^#(?:[0-9a-fA-F]{3}|[0-9a-fA-F]{6})$")
FONT = "system-ui, -apple-system, Segoe UI, Roboto, sans-serif"

def _num(v, default, lo, hi):
    try:
        return max(lo, min(hi, float(v)))
    except (TypeError, ValueError):
        return default

def _color(v, default):
    return v if isinstance(v, str) and HEX_RE.match(v) else default

def _txt(v, n=60):
    s = "" if v is None else str(v)
    return escape(s if len(s) <= n else s[: n - 1] + "...")

def _wrap(svg_body, w, h, title):
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="0 0 %d %d" '
        'role="img" aria-label="%s" font-family="%s">%s</svg>'
        % (w, h, w, h, _txt(title, 80), FONT, svg_body)
    )

def _bar_chart(p):
    w = int(_num(p.get("width"), 640, 200, 2000))
    h = int(_num(p.get("height"), 360, 120, 2000))
    title = p.get("title", "")
    color = _color(p.get("color"), "#4f46e5")
    data = p.get("data")
    if not isinstance(data, list) or not data:
        raise ValueError("bar_chart requiere 'data': lista de {label, value}")
    data = data[:MAX_ITEMS]
    vals = []
    for it in data:
        if not isinstance(it, dict):
            raise ValueError("cada item de 'data' debe ser objeto {label, value}")
        vals.append(_num(it.get("value"), 0.0, -1e12, 1e12))
    vmax = max(max(vals), 1e-9)
    left, right, top, bottom = 48, 16, 48 if title else 24, 48
    cw, ch = w - left - right, h - top - bottom
    slot = cw / len(data)
    bw = slot * 0.7
    parts = ['<rect width="100%%" height="100%%" fill="%s"/>' % _color(p.get("background"), "#ffffff")]
    if title:
        parts.append('<text x="%d" y="30" font-size="18" font-weight="600" fill="#111827">%s</text>' % (left, _txt(title)))
    parts.append('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="#9ca3af"/>' % (left, top + ch, w - right, top + ch))
    for i, (it, v) in enumerate(zip(data, vals)):
        bh = max(0.0, v / vmax) * ch
        x = left + i * slot + (slot - bw) / 2
        y = top + ch - bh
        parts.append('<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" rx="3" fill="%s"/>' % (x, y, bw, bh, color))
        parts.append('<text x="%.1f" y="%.1f" font-size="11" text-anchor="middle" fill="#374151">%g</text>' % (x + bw / 2, y - 4, v))
        parts.append('<text x="%.1f" y="%d" font-size="11" text-anchor="middle" fill="#374151">%s</text>' % (x + bw / 2, top + ch + 16, _txt(it.get("label"), 14)))
    return _wrap("".join(parts), w, h, title or "bar chart")

def _card(p):
    w = int(_num(p.get("width"), 420, 160, 1600))
    h = int(_num(p.get("height"), 200, 80, 1600))
    accent = _color(p.get("color"), "#4f46e5")
    title, body = p.get("title", ""), p.get("text", "")
    parts = [
        '<rect width="100%%" height="100%%" rx="14" fill="%s"/>' % _color(p.get("background"), "#ffffff"),
        '<rect width="100%" height="100%" rx="14" fill="none" stroke="#e5e7eb" stroke-width="2"/>',
        '<rect x="0" y="0" width="8" height="%d" rx="4" fill="%s"/>' % (h, accent),
        '<text x="28" y="48" font-size="22" font-weight="700" fill="#111827">%s</text>' % _txt(title, 40),
    ]
    words, line, y, maxc = str(body).split(), "", 82, max(10, int((w - 56) / 8))
    for wd in words:
        if len(line) + len(wd) + 1 > maxc:
            parts.append('<text x="28" y="%d" font-size="14" fill="#4b5563">%s</text>' % (y, escape(line)))
            line, y = wd, y + 20
            if y > h - 12:
                break
        else:
            line = (line + " " + wd).strip()
    if line and y <= h - 12:
        parts.append('<text x="28" y="%d" font-size="14" fill="#4b5563">%s</text>' % (y, escape(line)))
    return _wrap("".join(parts), w, h, title or "card")

def _badge(p):
    label, value = _txt(p.get("label", ""), 24), _txt(p.get("value", ""), 24)
    color = _color(p.get("color"), "#16a34a")
    lw, vw, h = 10 + 7 * len(str(p.get("label", ""))[:24]), 10 + 7 * len(str(p.get("value", ""))[:24]), 22
    w = lw + vw
    body = (
        '<rect width="%d" height="%d" rx="4" fill="#4b5563"/>'
        '<rect x="%d" width="%d" height="%d" rx="4" fill="%s"/>'
        '<text x="%d" y="15" font-size="12" fill="#fff" text-anchor="middle">%s</text>'
        '<text x="%d" y="15" font-size="12" fill="#fff" text-anchor="middle">%s</text>'
    ) % (w, h, lw, vw, h, color, lw / 2, label, lw + vw / 2, value)
    return _wrap(body, w, h, "%s %s" % (label, value))

KINDS = {"bar_chart": _bar_chart, "card": _card, "badge": _badge}

def analizar(*args, **kwargs):
    # Arieh llama: skill.analizar(payload, effective_config)
    # En payload vienen los params reales.
    params = {}
    for arg in args:
        if isinstance(arg, dict):
            # Si el argumento tiene la llave "params", esos son los params reales
            if "params" in arg and isinstance(arg["params"], dict):
                params = arg["params"]
                break
            # Si no tiene "params", pero tiene "type" o "tipo", es el diccionario directo
            elif "type" in arg or "tipo" in arg:
                params = arg
                break
                
    params = params or kwargs.get("params", {})
    kind = params.get("type", params.get("tipo", "card"))
    fn = KINDS.get(kind)
    if fn is None:
        return {"ok": False, "status": "error", "skill": SKILL, "code": "E_BAD_PARAMS",
                "detail": "type invalido '%s'; validos: %s" % (kind, ", ".join(sorted(KINDS)))}
    try:
        svg = fn(params)
    except ValueError as e:
        return {"ok": False, "status": "error", "skill": SKILL, "code": "E_BAD_PARAMS", "detail": str(e)}
    
    return {"ok": True, "status": "ok", "skill": SKILL,
            "data": {"svg": svg, "mime": "image/svg+xml", "bytes": len(svg.encode("utf-8"))}}

if __name__ == "__main__":
    import json
    r = analizar({"type": "bar_chart", "title": "Prueba", "data": [{"label": "A", "value": 3}, {"label": "B", "value": 7}]})
    print(json.dumps({"status": r["status"], "bytes": r.get("data", {}).get("bytes")}))
