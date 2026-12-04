"""Crea un resumen MP4 de CASA 18 con datos del proyecto."""
from pathlib import Path
import json
import subprocess
import tempfile
from PIL import Image, ImageDraw, ImageFont
try:
    import imageio_ffmpeg
except ModuleNotFoundError as exc:
    raise SystemExit(
        "Falta imageio-ffmpeg. Instale las dependencias con:\n"
        "py -3 -m pip install -r requirements.txt"
    ) from exc

# Las rutas parten de este archivo, sin depender de dónde se ejecuta Python.
BASE = Path(__file__).resolve().parent
config_predeterminada = {
    'nombre': 'Pedro Valencia',
    'titulo': 'CASA 18 | Sud America de Miramar',
    'segundos_por_placa': 4,
    'fondo': '#102b24',
    'acento': '#a9eb64',
}
archivo_config = next(
    (ruta for ruta in (BASE / 'config.json', BASE.parent / 'config.json')
     if ruta.exists()),
    None,
)
config = (json.loads(archivo_config.read_text(encoding='utf-8'))
          if archivo_config else config_predeterminada)

archivo_datos = next(
    (ruta for ruta in (BASE / 'datos.json', BASE.parent / 'datos.json')
     if ruta.exists()),
    None,
)
partidos = (json.loads(archivo_datos.read_text(encoding='utf-8'))
            if archivo_datos else [])
regular = [p for p in partidos if p['fase'] == 'Regular']
ganados = sum(p['favor'] > p['contra'] for p in regular)

# Texto, colores y duración se pueden personalizar en config.json.
placas = [
    (config['titulo'], [config['nombre'], 'Clausura 2026 | AMV', 'Primera Ascenso masculina']),
    ('La fase regular', [f'{len(regular)} registros oficiales', f'{ganados} victorias | {len(regular)-ganados} derrotas', '5 puntos | puesto 11 de 13']),
    ('Dos victorias', ['11/10: CASA 18 3-2 CAQ A', '18/10: CASA 18 3-1 CAQ B', 'Resultados desde la perspectiva de CASA 18']),
    ('Copa de Bronce', ['15/11: CASA 18 0-3 CDT B', '15/11: CASA 18 0-3 CDT D', '14 registros sumando ambas fases']),
    ('Leer bien los datos', ['24/10: CAGP 3-0 CASA 18, con tres 25-0.', 'La causa del marcador no fue confirmada.', 'Registros oficiales no equivale a juego en cancha.']),
    ('Fuentes', ['amv.ar/teams/9121', 'amv.ar/teams/9121/matches', 'Consulta: 03/12/2026 | Pedro Valencia'])
]

def fuente(tamano):
    # Busca una tipografía habitual y usa la de Pillow si no está disponible.
    for archivo in ['C:/Windows/Fonts/arial.ttf', '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf']:
        if Path(archivo).exists():
            return ImageFont.truetype(archivo, tamano)
    return ImageFont.load_default(size=tamano)

def crear_placa(titulo, lineas, indice):
    # Cada placa es una imagen RGB que luego se convierte en fotogramas.
    imagen = Image.new('RGB', (1280, 720), config['fondo'])
    dibujo = ImageDraw.Draw(imagen)
    dibujo.rectangle((0, 0, 20, 720), fill=config['acento'])
    dibujo.text((70, 60), 'SUDA / VOLEY', font=fuente(25), fill=config['acento'])
    dibujo.text((70, 155), titulo, font=fuente(42), fill='white')
    for numero, linea in enumerate(lineas):
        dibujo.text((70, 290 + numero * 65), linea, font=fuente(30), fill='white')
    dibujo.text((70, 645), f'{indice + 1} / {len(placas)}   ·   Pedro Valencia', font=fuente(22), fill=config['acento'])
    return imagen

def main():
    # FFmpeg recibe las imágenes por una tubería: no hacen falta archivos temporales.
    segundos = float(config['segundos_por_placa'])
    if not 1 <= segundos <= 60:
        raise ValueError('La duración por placa debe estar entre 1 y 60 segundos.')
    destino = BASE / 'video_pedro_valencia.mp4'
    comando = [imageio_ffmpeg.get_ffmpeg_exe(), '-y', '-loglevel', 'error',
               '-f', 'rawvideo', '-vcodec', 'rawvideo', '-s', '1280x720',
               '-pix_fmt', 'rgb24', '-r', '24', '-i', '-', '-an',
               '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', str(destino)]
    with tempfile.TemporaryFile() as errores:
        proceso = subprocess.Popen(comando, stdin=subprocess.PIPE, stderr=errores)
        try:
            for indice, (titulo, lineas) in enumerate(placas):
                imagen = crear_placa(titulo, lineas, indice)
                if indice == 0:
                    imagen.save(BASE / 'portada.png')
                for _ in range(round(segundos * 24)):
                    proceso.stdin.write(imagen.tobytes())
        finally:
            proceso.stdin.close()
        if proceso.wait() != 0:
            errores.seek(0)
            raise RuntimeError(errores.read().decode(errors='replace'))
    print(f'Video creado: {destino}')

if __name__ == '__main__':
    main()
