# CASA 18 — Pedro Valencia

Página educativa sobre CASA 18 del Club Atlético Sud América de Miramar.
Incluye 14 registros del Clausura 2026: 12 de fase regular y 2 de Copa de
Bronce, una tabla filtrable, ocho indicadores y un gráfico de balance.

La AMV registra al equipo en **Primera Ascenso masculina**. El “18” del
nombre no cambia la categoría oficial de esta competencia. No se presenta
este recorte como el historial completo de todos los torneos Sub 18.

## Abrir

Abrir `index.html` en un navegador. No necesita instalación ni servidor.
Los datos están en `datos.json` y su copia para la página en `datos.js`;
si se corrige un dato hay que actualizar ambas copias.

## Video

Desde la carpeta del proyecto:

```powershell
python -m pip install -r python/requirements.txt
python python/crear_video.py
```

El MP4 se guarda en `python/video_pedro_valencia.mp4`. Es un resumen visual
sin audio, no una grabación de la defensa oral. `python/config.json`
permite cambiar texto, colores y duración. El programa es una alternativa
funcional: no se recibió el creador utilizado en clase y falta comparar
con ese material para cumplir esa parte exacta de la consigna.

## Fuentes y alcance

- [Equipo y tabla de AMV](https://amv.ar/teams/9121)
- [Historial completo de este equipo](https://amv.ar/teams/9121/matches)
- [Instagram del club](https://www.instagram.com/voley_sudamerica/)

Consultados el 03/12/2026. Cada partido tiene su enlace en la página.
El 24/10 figura un 0-3 con tres parciales 0-25; no se confirmó la causa.
Por eso se habla de registros oficiales, no de 14 encuentros efectivamente
disputados en cancha. Instagram se revisó para la identidad y colores;
no se confundieron posteos de otras categorías con resultados de CASA 18.

## Antes de entregar

- Hacer personalmente los tres cambios manuales y registrarlos en `prompts.txt`.
- Revisar personalmente tres datos con los enlaces y entender el cálculo.
- Comparar el programa con el usado en clase y realizar sus tres cambios.
- Publicar el repositorio y probar el enlace desde un celular real.
- Grabar una explicación con palabras propias y practicar cambios en vivo.

El proyecto se preparó con asistencia de IA. El historial local refleja
cinco incorporaciones reales de archivos, sin atribuir cambios manuales
al alumno. Ver `SUBIR_A_GITHUB.md` y `GUIA_EXPLICACION.md`.
