from pathlib import Path
import json
import re

index = Path("index.html")
html = index.read_text(encoding="utf-8")
prompts = {
    path.as_posix(): path.read_text(encoding="utf-8")
    for path in sorted(Path("prompts").glob("*.txt"))
}
inline = "var INLINE_PROMPTS=" + json.dumps(prompts, ensure_ascii=True) + ";\n"
pattern = r"var INLINE_PROMPTS=.*?;\nvar CATS="
html, count = re.subn(pattern, lambda _: inline + "var CATS=", html, count=1, flags=re.S)
if count != 1:
    raise RuntimeError("INLINE_PROMPTS block was not found")
index.write_text(html, encoding="utf-8")