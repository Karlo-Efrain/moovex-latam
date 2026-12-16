"""Chunking por capítulos (detecta títulos con regex)."""
import re

CHAPTER_RE = re.compile(
    r"^(cap[ií]tulo|chapter|secci[oó]n|section)\s+\d+",
    re.IGNORECASE | re.MULTILINE,
)

def chunk(text: str) -> list[dict]:
    matches = list(CHAPTER_RE.finditer(text))
    if not matches:
        # Si no hay capítulos, devolver el texto completo como 1 chunk
        return [{
            "index": 0,
            "content": text,
            "desc": "documento completo (sin capítulos)",
            "tokens": len(text) // 4,
        }]
    chunks = []
    for idx, m in enumerate(matches):
        start = m.start()
        end = matches[idx + 1].start() if idx + 1 < len(matches) else len(text)
        content = text[start:end]
        title = m.group(0).strip()
        chunks.append({
            "index": idx,
            "content": content,
            "desc": title,
            "tokens": len(content) // 4,
        })
    return chunks
