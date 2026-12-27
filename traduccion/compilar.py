"""Genera app/src/Data/Lang/es_ES/pob.lua desde es.txt y registra el idioma."""
import pathlib
import re

root = pathlib.Path(__file__).resolve().parent.parent
src = root / "app" / "src"
zh = (src / "Data/Lang/zh_TW/pob.lua").read_text(encoding="utf-8")
keys = set(re.findall(r'^\t\["((?:[^"\\]|\\.)*)"\]\s*=', zh, re.M))
spec = re.compile(r"%[-+#0-9.]*[a-zA-Z%]")

out, bad = {}, []
pend = (root / "traduccion/pendientes.lst").read_text(encoding="utf-8").split("\n")
lines = (root / "traduccion/es.txt").read_text(encoding="utf-8").splitlines()
for f in sorted((root / "traduccion").glob("num*.txt")):
    for row in f.read_text(encoding="utf-8").splitlines():
        if row.strip():
            n, es_text = row.split("|", 1)
            lines.append(pend[int(n) - 1] + " ~ " + es_text)
color = re.compile(r"\^x[0-9A-Fa-f]{6}")
for line in lines:
    if not line.strip():
        continue
    en, es = line.split(" ~ ", 1)
    es = re.sub(r'(?<!\\)"', r'\\"', es)
    if en not in keys or sorted(color.findall(en)) != sorted(color.findall(es)) or (not en.startswith("%Inc") and spec.findall(en) != spec.findall(es)):
        bad.append(en)
        continue
    out[en] = es

dest = src / "Data/Lang/es_ES/pob.lua"
dest.parent.mkdir(parents=True, exist_ok=True)
body = "".join(f'\t["{k}"] = "{v}",\n' for k, v in out.items())
dest.write_text("return {\n" + body + "}\n", encoding="utf-8", newline="\n")

lang = src / "Modules/Lang.lua"
text = lang.read_bytes()
if b'"es_ES"' not in text:
    anchor = b'{ label = "English", locale = "en_US" },'
    assert anchor in text
    entry = '\n\t\t{ label = "Español", locale = "es_ES" },'.encode("utf-8")
    lang.write_bytes(text.replace(anchor, anchor + entry))

print(f"traducidas={len(out)} de {len(keys)}  descartadas={len(bad)}")
for k in bad:
    print("  descartada:", k)


def compile_domain(domain, list_name, pattern, check):
    keys = (root / "traduccion" / list_name).read_text(encoding="utf-8").rstrip("\n").split("\n")
    table, rejected, seen = {}, [], set()
    for f in sorted((root / "traduccion").glob(pattern)):
        for row in f.read_text(encoding="utf-8").splitlines():
            if not row.strip():
                continue
            n, es_text = row.split("|", 1)
            seen.add(int(n))
            en = keys[int(n) - 1]
            if not check(en, es_text):
                rejected.append((int(n), en, es_text))
                continue
            table[en] = es_text.strip()

    def lua(s):
        return s.replace("\\", "\\\\").replace('"', '\\"')

    body = "".join(f'\t["{lua(k)}"] = "{lua(v)}",\n' for k, v in table.items())
    (src / f"Data/Lang/es_ES/{domain}.lua").write_text("return {\n" + body + "}\n", encoding="utf-8", newline="\n")
    print(f"{domain}: traducidas={len(table)} de {len(keys)}  descartadas={len(rejected)}  sin traducir={len(keys) - len(seen)}")
    for item in rejected:
        print("  descartada:", item)


holder = re.compile(r"\{\d+\}")
compile_domain("stats", "stats.lst", "st*.txt",
               lambda en, es: sorted(holder.findall(en)) == sorted(holder.findall(es)) and sorted(color.findall(en)) == sorted(color.findall(es)))
compile_domain("passives", "names.lst", "nm*.txt", lambda en, es: bool(es.strip()))
