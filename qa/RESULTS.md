# Control de calidad · 1.0 RC2

**21 de diciembre de 2026.** Pruebas realizadas en Linux. Los números de versión internos son 1.001. RC2 identifica este paquete de evaluación.

| Prueba | Resultado |
|---|---|
| OpenType Sanitizer 9.2.0 | 24 archivos pasaron. Son 22 para usuarios y dos candidatos para el catálogo. |
| Mapa de caracteres | 1018 puntos de código por fuente, 319/319 de GF Latin Core según glyphsets 1.1.0. Incluye espacios, marcas y símbolos. |
| Variación | Eje wght 100–900, valor predeterminado 400, nueve instancias por variable. |
| HarfBuzz | Once cadenas de prueba en cada TTF. Seis posiciones en cada variable. Sin sustituciones por el glifo ausente. No certifica cada idioma. |
| Comparación rasterizada | A 54 px se contrastó la cobertura de tinta de cada carácter estático con la instancia variable correspondiente. Máxima diferencia relativa estabilizada de 0,018. Ver sources/compare.py. No mide todas las diferencias de forma. |
| Chromium 158 | Página y probador sin conexión a 360, 390, 768 y 1440 px. Carga de ambas fuentes, cambio de idioma, peso 765, cursiva, reinicio y descarga binaria idéntica al ZIP. |

## Lenguas y legibilidad

En Hyperglot 0.8.1 se seleccionaron todas las ortografías con script Latin, estado primary y campo base no vacío, sin aplicar un filtro de vitalidad. Para cada una se compararon los campos base y auxiliary normalizados en NFC con el mapa Unicode, excluyendo espacios de separación. La versión RC1 cubría los dos campos en 349 casos. RC2 los cubre en 555 casos asociados a 551 códigos de idioma distintos. Ver coverage.csv y sources/coverage.py. Los repertorios concatenados se probaron con HarfBuzz en 24 archivos, en NFC y NFD. No hubo glifos ausentes. Esto no supone haber comprobado todos los dialectos, la puntuación, los usos históricos, las convenciones locales o la calidad del dibujo en cada lengua.

Las 31 muestras de documentation/examples.json sumaron 2604 pruebas de composición, contando archivos, pesos seleccionados y ambas codificaciones. En cada par NFC/NFD coincidieron glifos, avances horizontales y desplazamientos. Se validó el cero tachado opcional sin cambio de ancho y la presencia de mkmk para posicionar marcas combinadas. Las muestras de inglés antiguo cubren caracteres escogidos en escritura latina. No se incluye alfabeto rúnico.

Cobertura de cuatro conjuntos de glyphsets 1.1.0, con solapamientos entre ellos. GF Latin Core 319/319, Plus 110/110, Beyond 134/134 y Vietnamese 231/231. No se suman sus tamaños. Los resultados prueban presencia de caracteres, sin aval del equipo de Google Fonts.

## Google Fonts

FontBakery 1.1.0, perfil googlefonts, sin red, sobre las dos fuentes de submission con el nombre alternativo Will Oban Sans. De 455 ejecuciones, 255 aprobadas, 14 advertencias, 17 informativas, 169 omitidas y cero fallos. La ficha contiene la URL del repositorio WillObando/willoban-sans. El resultado local no implica aprobación de Google Fonts.

Las siete advertencias por archivo afectan a la revisión manual del carón, ausencia de avar en el eje lineal, segmentos que se superponen, guion discrecional, artículo de presentación, subconjuntos de caracteres y código de proveedor NONE. Los contornos conservan solapes para evitar pérdidas de trazos al interpolar. El navegador probado los representó correctamente en las muestras. Revisar exportación a curvas con las herramientas editoriales de destino.

La familia principal mantiene la grafía WillOban Sans solicitada. El perfil cuestionó la mayúscula interna. La copia de submission usa espacios en el nombre visible y comparte identificadores PostScript con la principal. No distribuir ambas simultáneamente. Definir el nombre con los revisores antes de la distribución estable.

## Repetir las pruebas

Desde la raíz, instalar las dependencias del proyecto. Para las pruebas adicionales se necesitan Pillow, NumPy, Playwright con Chromium y fontbakery[googlefonts]==1.1.0. Para usar un Chromium instalado, definir CHROMIUM con la ruta al ejecutable.

~~~sh
python sources/verify.py
python sources/coverage.py
python sources/compare.py
python qa/browser.py
python qa/interaction.py
fontbakery check-googlefonts --skip-network --json qa/fontbakery-googlefonts.json submission/*.ttf
~~~

Repetir FontBakery sin --skip-network al abrir el repositorio público y revisar los controles omitidos. Faltan pruebas físicas en papel, en aplicaciones nativas de Windows, macOS y móviles, y revisión lingüística por lectores de cada idioma. No se ha verificado la titularidad marcaria internacional.
