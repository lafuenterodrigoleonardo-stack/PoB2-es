import pathlib,re
root=pathlib.Path(__file__).resolve().parent.parent
src=root/"app/src"
zh=(src/"Data/Lang/zh_TW/pob.lua").read_text(encoding="utf-8")
keys=list(dict.fromkeys(re.findall(r'^\t\["((?:[^"\\]|\\.)*)"\]\s*=',zh,re.M)))
done={l.split(" ~ ",1)[0] for f in (root/"traduccion").glob("*.txt") if f.name.startswith("es") for l in f.read_text(encoding="utf-8").splitlines() if " ~ " in l}
files=["Modules/ConfigOptions.lua","Modules/CalcSections.lua","Modules/BuildDisplayStats.lua","Classes/ConfigTab.lua","Classes/CalcsTab.lua","Modules/Calc*.lua","Classes/SkillsTab.lua","Classes/Gem*.lua","Classes/Item*.lua","Classes/*.lua","Modules/*.lua"]
order=[];seen=set(done)
for pat in files:
    text="".join(p.read_text(encoding="utf-8",errors="replace") for p in sorted(src.glob(pat)))
    for k in keys:
        if k not in seen and k in text: seen.add(k);order.append(k)
order+=[k for k in keys if k not in seen]
(root/"traduccion/pendientes.lst").write_text("\n".join(order)+"\n",encoding="utf-8")
print(len(order))
