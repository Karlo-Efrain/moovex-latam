"""Parser YAML mínimo para configs simples.

Soporta: dicts anidados, listas con guiones, listas inline [a, b, c],
strings, ints, floats, bools, null.
NO soporta: anchors, aliases, multi-line (| o >), flow dicts {a: b}.
"""
import re

def load(path):
    with open(path, encoding="utf-8") as f:
        return _parse(f.read())

def _parse(text):
    lines = []
    for raw in text.splitlines():
        if not raw.strip() or raw.lstrip().startswith("#"):
            continue
        indent = len(raw) - len(raw.lstrip())
        content = raw.strip()
        lines.append((indent, content))
    value, _ = _parse_block(lines, 0, 0)
    return value

def _parse_block(lines, i, indent):
    result = {}
    while i < len(lines):
        cur_indent, content = lines[i]
        if cur_indent < indent:
            break
        if cur_indent > indent:
            i += 1
            continue
        if ":" not in content:
            i += 1
            continue
        key, _, rest = content.partition(":")
        key = key.strip()
        rest = rest.strip()
        if rest:
            result[key] = _coerce(rest)
            i += 1
        else:
            i += 1
            if i < len(lines) and lines[i][0] > indent:
                child_indent = lines[i][0]
                if lines[i][1].startswith("- "):
                    child, i = _parse_list(lines, i, child_indent)
                else:
                    child, i = _parse_block(lines, i, child_indent)
                result[key] = child
            else:
                result[key] = None
    return result, i

def _parse_list(lines, i, indent):
    result = []
    while i < len(lines):
        cur_indent, content = lines[i]
        if cur_indent < indent or not content.startswith("- "):
            break
        item = content[2:].strip()
        if ":" in item:
            k, _, v = item.partition(":")
            result.append({k.strip(): _coerce(v.strip())})
            i += 1
        else:
            result.append(_coerce(item))
            i += 1
    return result, i

def _coerce(s):
    """Convierte un string escalar al tipo Python adecuado."""
    if s is None:
        return None
    s = s.strip()
    if s in ("true", "True", "yes", "on"):
        return True
    if s in ("false", "False", "no", "off"):
        return False
    if s in ("null", "~", ""):
        return None
    # Lista inline [a, b, c]
    if s.startswith("[") and s.endswith("]"):
        inner = s[1:-1].strip()
        if not inner:
            return []
        return [_coerce(x.strip()) for x in inner.split(",")]
    # Comillas
    if (s.startswith('"') and s.endswith('"')) or (s.startswith("'") and s.endswith("'")):
        return s[1:-1]
    # Números
    try:
        return int(s)
    except ValueError:
        pass
    try:
        return float(s)
    except ValueError:
        pass
    return s
