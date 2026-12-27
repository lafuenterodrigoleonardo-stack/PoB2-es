# Path of Building (PoE2) en español

Versión **no oficial** de Path of Building para Path of Exile 2 con la interfaz en español.
No está afiliada a Grinding Gear Games ni a Path of Building Community.

Se basa en [woolkingx/PathOfBuilding-PoE2-i18n](https://github.com/woolkingx/PathOfBuilding-PoE2-i18n) **v0.23.1-i1**.
Es una versión **anterior** a la actual de Path of Building: los datos del juego pueden estar desactualizados.

## Instalación (Windows de 64 bits)

1. Descarga `PoB2-es-0.23.1-portable.zip` desde la sección **Releases** de este repositorio.
2. Descomprímelo en una carpeta propia, fuera de `Archivos de programa`.
3. Abre `PoB2-es\pob2-i18n.exe`.

Ya viene en español. Tus builds y ajustes se guardan dentro de esa carpeta, así que no toca
los de una instalación oficial de Path of Building.

SHA-256 del ZIP: `1087571480965bd5bc1667265269e76c351ffef6e4124710253c1b8e25b6bbaa`

## Qué está traducido

| Parte | Estado |
|---|---|
| Nombres de pasivas del árbol | 1998 de 1998 |
| Textos de pasivas del árbol | 1583 de 1583 plantillas |
| Interfaz general | 3105 de 3190 |
| Gemas y nombres de objetos | Sin traducir |
| Modificadores de objetos | Solo los que coinciden con un texto del árbol |

Las traducciones son propias, **no son los términos oficiales del juego**.
No se han revisado todas las pantallas, así que puede haber textos cortados o mal traducidos.
Si ves alguno, abre una *issue* con una captura.

## Cambios respecto del fork original

- Añadido `src/Data/Lang/es_ES/` y el idioma "Español" en `src/Modules/Lang.lua`.
- `src/Modules/Main.lua`: los datos de usuario se guardan siempre junto al programa.
- Añadido `src/Settings.xml` para que arranque en español.

El programa muestra "Error al buscar actualizaciones" y no se actualiza solo.

## Para colaborar con la traducción

Los textos están en `traduccion/`. Renombra la carpeta del programa a `app`, coloca `traduccion` a su lado
y ejecuta:

```
python -I traduccion/compilar.py
```

No regeneres los archivos `.lst`: las traducciones numeradas dependen del orden de sus líneas.

## Licencia y créditos

MIT, igual que Path of Building y el fork i18n. Ver `LICENSE.md`, que incluye los avisos de
componentes de terceros. Gracias a Path of Building Community y a woolkingx.
