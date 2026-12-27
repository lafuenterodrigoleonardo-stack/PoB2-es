"""Arma publicar/PoB2-es-0.23.1-portable.zip desde el ZIP original del fork (sin datos personales)."""
import hashlib, pathlib, zipfile

root = pathlib.Path(__file__).resolve().parent.parent
original = root / "descarga/pob2-i18n-0.23.1-i1-win32-portable.zip"
final = root / "publicar/PoB2-es-0.23.1-portable.zip"
final.parent.mkdir(exist_ok=True)
settings = b'<?xml version="1.0" encoding="UTF-8"?>\n<PathOfBuilding2>\n\t<Misc langLocale="es_ES"/>\n</PathOfBuilding2>\n'
entry = '\n\t\t{ label = "Espa\u00f1ol", locale = "es_ES" },'.encode("utf-8")
anchor = b'{ label = "English", locale = "en_US" },'
cond = b"if launch.devMode or (GetScriptPath() == GetRuntimePath() and not launch.installedMode) then"

with zipfile.ZipFile(original) as src, zipfile.ZipFile(final, "w", zipfile.ZIP_DEFLATED) as dst:
    for info in src.infolist():
        data = src.read(info)
        if info.filename == "src/Modules/Lang.lua":
            assert anchor in data
            data = data.replace(anchor, anchor + entry)
        elif info.filename == "src/Modules/Main.lua":
            assert data.count(cond) == 1
            data = data.replace(cond, b"if true then -- PoB2-es: datos siempre dentro de esta carpeta")
        info.filename = "PoB2-es/" + info.filename
        dst.writestr(info, data, compress_type=zipfile.ZIP_DEFLATED)
    for name in ("pob", "stats", "passives"):
        dst.write(root / f"app/src/Data/Lang/es_ES/{name}.lua", f"PoB2-es/src/Data/Lang/es_ES/{name}.lua")
    dst.writestr("PoB2-es/src/Settings.xml", settings)

# comprobacion: que cambia respecto del original y del app/ ya probado
with zipfile.ZipFile(original) as a, zipfile.ZipFile(final) as b:
    assert b.testzip() is None
    old = {i.filename: i.CRC for i in a.infolist()}
    new = {i.filename.removeprefix("PoB2-es/"): i.CRC for i in b.infolist()}
    print("eliminados:", sorted(set(old) - set(new)))
    print("nuevos:", sorted(set(new) - set(old)))
    print("modificados:", sorted(k for k in old if k in new and old[k] != new[k]))
    for k in ("src/Modules/Lang.lua", "src/Modules/Main.lua"):
        print(k, "igual al probado:", b.read("PoB2-es/" + k) == (root / "app" / k).read_bytes())
print("bytes", final.stat().st_size)
print("sha256", hashlib.sha256(final.read_bytes()).hexdigest())
