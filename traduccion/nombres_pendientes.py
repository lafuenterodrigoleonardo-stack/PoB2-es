import json, pathlib
root = pathlib.Path(__file__).resolve().parent.parent
tree = json.loads((root/"app/src/TreeData/0_5/tree.json").read_text(encoding="utf-8"))
nodes = tree["nodes"]
nodes = nodes.values() if isinstance(nodes, dict) else nodes
names = sorted({n["name"] for n in nodes if isinstance(n, dict) and n.get("name")})
(root/"traduccion/names.lst").write_text("\n".join(names)+"\n", encoding="utf-8")
print(len(names))
