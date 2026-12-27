import json,re,pathlib
root=pathlib.Path(__file__).resolve().parent.parent
src=root/"app/src"
d=json.load(open(src/"TreeData/0_5/tree.json",encoding="utf-8"))
nodes=d["nodes"].values() if isinstance(d["nodes"],dict) else d["nodes"]
tpl={}
for n in nodes:
    for s in n.get("stats",[]):
        for line in s.split("\n"):
            i=iter(range(20))
            k=re.sub(r"[+-]?\d+\.?\d*",lambda m:"{%d}"%next(i),line)
            tpl[k]=1
keys=sorted(tpl,key=lambda k:(re.sub(r"\{\d\}%? ?","",k)))
(root/"traduccion/stats.lst").write_text("\n".join(keys)+"\n",encoding="utf-8")
print(len(keys))
