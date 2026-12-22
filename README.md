# WillOban Sans

**1.0 RC2 · William Eduard Obando Tirado · SIL Open Font License 1.1**

[Try online / Probar en línea](https://willoban-sans.cheery-luck-8544.chatgpt.site) · [Download / Descargar](https://willoban-sans.cheery-luck-8544.chatgpt.site/WillObanSans-Fonts.zip) · [Installation / Instalación](INSTALL.md) · [License / Licencia](OFL.txt)

WillOban Sans is a geometric type family for headings, editorial projects and interfaces. Compare the curved foot of the lowercase l with the barred capital I and the angled numeral 1. Figures have equal advances within each style. Both upright and italic files include a continuous weight axis from 100 to 900. The italic has a 10° slant and redrawn a, f and l.

WillOban Sans es una familia geométrica para títulos, proyectos editoriales e interfaces. La curva de la l minúscula permite distinguirla de la I mayúscula y del número 1. Las cifras tienen el mismo ancho en cada estilo. La cursiva tiene una inclinación de 10° y dibujos específicos para a, f y l.

<img src="launch/WillOban-1.png" width="31%" alt="WillOban Sans"> <img src="launch/WillOban-2.png" width="31%" alt="Nine weights"> <img src="launch/WillOban-3.png" width="31%" alt="Text and figures">

RC2 adds 31 language samples and optional slashed zero (OpenType zero). See [the coverage report](qa/RESULTS.md) for the scope of testing, including the distinction between encoded characters and reader validation.

La RC2 incluye 31 ejemplos de idioma y cero tachado opcional. Abre [la comparación de lectura](lectura.html) en un navegador junto con la carpeta de fuentes.

## Files / Archivos

- `fonts/ttf` — 18 static TrueType styles / 18 estilos estáticos.
- `fonts/variable` — Upright and italic variable fonts / redonda y cursiva variables.
- `fonts/web` — Two WOFF2 files and CSS / dos fuentes web y CSS.
- `WillObanSans.html` — Open locally for an offline tester with a built-in download / probador sin conexión con descarga integrada.
- `index.html` — Public site entry point / página para alojamiento web. Preserve the folders and ZIP.
- `documentation/characters.txt` — 1018 Unicode entries per style, including spaces and combining marks. Latin script. No Greek or Cyrillic alphabet.
- `submission` — Separate naming build for Google Fonts review only. Do not install alongside the main release. No approval or endorsement is implied.

## Editable sources / Fuentes editables

[Roman designspace](sources/WillObanSans-Roman.designspace) · [Italic designspace](sources/WillObanSans-Italic.designspace) · [UFO build and verification](sources/README.md)

Each designspace links three editable UFO 3 masters at weights 100, 400 and 900. The catalog menu name is **Will Oban Sans**. Run `python sources/build_editable.py` with the [editable build dependencies](sources/requirements-editable.txt) to compile directly from those masters.

Cada archivo de diseño enlaza tres maestros UFO editables. Para compilar sus cambios, sigue las [instrucciones de edición](sources/README.md). El proceso que sigue usa el generador original de la RC2.

## Build / Compilación

Use Python 3.12 and Bash. From the repository root, create an isolated environment and install the dependencies once.

~~~sh
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
~~~

With the environment active, build and test the family in one command.

~~~sh
bash sources/build.sh
~~~

The script builds the static, variable and web fonts and the two Google Fonts candidates. It checks the fonts, regenerates the offline specimen and ZIP, and updates SHA256SUMS. Run it in a clean checkout because it replaces generated files. For detailed test coverage, see [QA](qa/RESULTS.md).

Con Python 3.12 y el entorno activo, ejecuta `bash sources/build.sh` desde la raíz del repositorio. El proceso regenera las fuentes, las pruebas de cobertura, el probador local, el ZIP y su suma de verificación.

The Python sources construct the outlines, metrics, kerning, marks and variable masters. This project uses AI-assisted drawing and code generation. See AUTHORS.txt. The font files are under the SIL OFL 1.1. Include the copyright and license when redistributing them. No reserved font names are declared.

## Feedback / Comentarios

When reporting a problem, include the exact text, weight, style, size, platform, app version and a screenshot. Indica la cadena exacta, peso, estilo, tamaño, sistema operativo y aplicación. Los resultados de las pruebas y sus límites se describen en `qa/RESULTS.md`.
