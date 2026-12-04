# Inteligencia Artificial — web del libro

Web del libro de texto universitario **Inteligencia Artificial**, de Francisco Martín Rico y
Esther Aguado González, con el PDF del libro y las diapositivas de cada tema.

Web: https://intelligentroboticslab.gsyc.urjc.es/book_ia_web/

## Estructura

```
index.html, sitemap.xml   generados por build.py (no editar a mano)
build.py                  textos de la página y plantilla
styles.css                estilo
pdf/                      libro y diapositivas (pdf/diapositivas/ia-tema-NN.pdf)
img/                      portada, miniaturas de las diapositivas, ilustraciones, logo y favicons
robots.txt, .nojekyll     para buscadores y GitHub Pages
```

## Cómo actualizar

1. Compilar el libro y las diapositivas en el repositorio del libro (`make book`, `make slides`).
2. Comprimir los PDF y copiarlos aquí:

   ```
   gs -q -dNOPAUSE -dBATCH -dSAFER -sDEVICE=pdfwrite -dCompatibilityLevel=1.6 \
      -dPDFSETTINGS=/ebook -dDetectDuplicateImages=true \
      -sOutputFile=pdf/inteligencia-artificial-libro.pdf build/ia_book/ia_book.pdf
   gs ... -dPDFSETTINGS=/printer ... -sOutputFile=pdf/diapositivas/ia-tema-NN.pdf build/ia_slides/slides_chN.pdf
   ```

   El libro va con `/ebook` (150 ppp, para leer en pantalla) y las diapositivas con `/printer`
   (300 ppp, para proyectar). Sin comprimir, el libro supera el límite de 100 MB de GitHub.
3. Regenerar las miniaturas (primera página de cada PDF):

   ```
   pdftoppm -png -f 1 -l 1 -scale-to-x 640 -scale-to-y -1 -singlefile \
      pdf/diapositivas/ia-tema-NN.pdf img/diapositivas/ia-tema-NN
   ```

4. Si cambian la versión, el número de páginas o los textos, editar `build.py` y ejecutar
   `python3 build.py`.

## Licencia

El libro y las diapositivas se distribuyen bajo la licencia
[Creative Commons Reconocimiento-NoComercial-SinObraDerivada 4.0 Internacional (CC BY-NC-ND 4.0)](https://creativecommons.org/licenses/by-nc-nd/4.0/).

Intelligent Robotics Lab — Universidad Rey Juan Carlos (URJC)
