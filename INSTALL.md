# Instalar WillOban Sans

Descomprime el ZIP. Si ya instalaste la versión 0.1 o la RC1, retírala antes de instalar la nueva. Elige una sola de estas opciones para evitar entradas duplicadas.

- **Aplicaciones modernas**. Instala ambos TTF de `fonts/variable`. Ajusta el peso de 100 a 900 en aplicaciones que admitan fuentes variables.
- **Compatibilidad**. Instala los TTF que necesites de `fonts/ttf`. Para documentos habituales bastan Regular, Italic, Bold y BoldItalic. Algunos programas muestran los demás pesos como familias separadas.
- **Windows**. Selecciona los archivos y elige «Instalar» en el menú contextual. En macOS, ábrelos con Catálogo Tipográfico. Reinicia tu aplicación.
- **Web**. Copia la carpeta `fonts/web` y el archivo OFL.txt al proyecto. Enlaza la hoja de estilos y usa el siguiente ejemplo. Los dos WOFF2 tienen peso variable.
- **Móvil**. Usa la muestra web para probarla. La instalación como fuente del sistema depende del dispositivo y de la aplicación.

~~~html
<link rel="stylesheet" href="fonts/web/WillObanSans.css">
<style>
body { font-family: "WillOban Sans", sans-serif; font-weight: 400; line-height: 1.5; }
h1 { font-weight: 720; }
em { font-style: italic; }
</style>
~~~

Para títulos prueba 600–800. En párrafos empieza con 400–500 y comprueba los acentos en la altura de línea elegida. Usa texto Unicode NFC. Antes de imprimir un libro o una tirada, imprime una página a tamaño real con números, notas y signos de apertura.

# Install WillOban Sans

Extract the archive. Remove the previous prototype if installed. Choose either both variable TTFs for apps with axis controls or the individual static TTFs for compatibility. Avoid installing both sets. On Windows use Install from the context menu. On macOS use Font Book. Restart the application. For the web, copy the web folder and OFL.txt, then use the example above. Test line spacing, accents and numerals in your own workflow before printing.
