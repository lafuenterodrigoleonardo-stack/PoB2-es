"""Carga Lang.lua con el LuaJIT del fork y traduce todos los nombres y textos del árbol."""
import ctypes as c
import json, pathlib

root = pathlib.Path(__file__).resolve().parent.parent
src = (root / "app" / "src").as_posix()
tree = json.loads((root / "app/src/TreeData/0_5/tree.json").read_text(encoding="utf-8"))
nodes = tree["nodes"]
nodes = list(nodes.values() if isinstance(nodes, dict) else nodes)

def q(s):
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"').replace("\n", "\\n") + '"'

names, lines = set(), set()
for n in nodes:
    if not isinstance(n, dict):
        continue
    if n.get("name"):
        names.add(n["name"])
    for stat in n.get("stats") or []:
        lines.update(x for x in stat.split("\n") if x)

code = f"""
local base = {q(src)} .. "/"
function LoadModule(p) return dofile(base .. p .. ".lua") end
function PCall(f, ...)
  local ok, r = pcall(f, ...)
  if ok then return nil, r end
  return r
end
local lang = dofile(base .. "Modules/Lang.lua")
lang:SetLocale("es_ES")
for _, d in ipairs({{"pob", "stats", "passives"}}) do
  local t = dofile(base .. "Data/Lang/es_ES/" .. d .. ".lua")
  local n = 0; for _ in pairs(t) do n = n + 1 end
  print(d, "entradas", n)
end
local function probe(list, fn, label)
  local same = {{}}
  for _, s in ipairs(list) do if lang[fn](lang, s) == s then same[#same + 1] = s end end
  print(label, "total", #list, "sin cambio", #same)
  for i = 1, math.min(#same, 15) do print("   ", same[i]) end
end
probe({{{",".join(q(s) for s in sorted(names))}}}, "Passive", "nombres")
probe({{{",".join(q(s) for s in sorted(lines))}}}, "Stat", "lineas")
print(lang:Passive("Accuracy"), "|", lang:Stat("+10 to Strength"), "|", lang:Stat("15% increased Attack Speed"))
"""

L_ = c.CDLL(str(root / "app" / "lua51.dll"))
L_.luaL_newstate.restype = c.c_void_p
L_.luaL_openlibs.argtypes = [c.c_void_p]
L_.luaL_loadbuffer.argtypes = [c.c_void_p, c.c_char_p, c.c_size_t, c.c_char_p]
L_.lua_pcall.argtypes = [c.c_void_p, c.c_int, c.c_int, c.c_int]
L_.lua_tolstring.argtypes = [c.c_void_p, c.c_int, c.c_void_p]
L_.lua_tolstring.restype = c.c_char_p
state = L_.luaL_newstate()
L_.luaL_openlibs(state)
# print() va a un archivo para leerlo desde Python
out = root / "traduccion" / "probar.out"
code = f'local fh = io.open({q(out.as_posix())}, "wb")\nlocal function print(...) local t = {{...}}; for i = 1, select("#", ...) do t[i] = tostring(t[i]) end; fh:write(table.concat(t, " "), "\\n") end\n' + code + "fh:close()\n"
data = code.encode("utf-8")
if L_.luaL_loadbuffer(state, data, len(data), b"probar") or L_.lua_pcall(state, 0, 0, 0):
    raise SystemExit("error de Lua: " + L_.lua_tolstring(state, -1, None).decode("utf-8", "replace"))
print(out.read_text(encoding="utf-8"))
