#!/usr/bin/env python3
"""Arma la calculadora para una sola computadora: un .zip con un solo archivo que se abre con doble clic.

    python3 local/armar-paquete.py RUTA/datos-iniciales.js [carpeta-de-salida]

Deja en la carpeta de salida (por omisión, la actual) «calculadora-sanfon.zip» con:

    calculadora-sanfon/
        Calculadora SANFON.html   la calculadora con todo adentro: librerías de PDF y fórmulas del libro
        LEEME - Cómo usar.txt
        datos/                    aquí se guarda todo (empieza vacía)

Todo va dentro del .html para que no haya archivos .js ni .bat: así Gmail deja mandarlo,
Windows no muestra avisos de seguridad y la persona solo tiene que abrir un archivo.

datos-iniciales.js trae todas las fórmulas: es privado y no se sube al repositorio.
Debe definir  window.SANFON_INICIALES = { materias: [...], formulas: [...] }.
"""
import os
import re
import sys
import zipfile

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(AQUI)
NOMBRE_HTML = 'Calculadora SANFON.html'
CARPETA = 'calculadora-sanfon'


def leer(ruta):
    with open(ruta, encoding='utf-8') as f:
        return f.read()


def en_linea(js, de_donde):
    # Un «</script» dentro del código cerraría la etiqueta antes de tiempo.
    js = re.sub(r'</(script)', r'<\\/\1', js, flags=re.I)
    return f'<script>/* {de_donde} */\n{js}\n</script>'


def una_vez(texto, viejo, nuevo):
    if texto.count(viejo) != 1:
        sys.exit(f'No encontré exactamente una vez: {viejo}')
    return texto.replace(viejo, nuevo)


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    iniciales = leer(sys.argv[1])
    if 'SANFON_INICIALES' not in iniciales:
        sys.exit('Ese archivo no define window.SANFON_INICIALES.')
    salida = os.path.abspath(sys.argv[2] if len(sys.argv) > 2 else '.')

    html = leer(os.path.join(RAIZ, 'index.html'))
    vendor = os.path.join(RAIZ, 'vendor')
    html = una_vez(html, '<script src="config.js"></script>',
                   "<script>window.SANFON_CONFIG = { modo: 'local' }; // versión para una sola computadora</script>")
    html = una_vez(html, '<script src="vendor/supabase.js"></script>',
                   en_linea(leer(os.path.join(vendor, 'jspdf.umd.min.js')), 'jsPDF 2.5.1 (MIT) — https://github.com/parallax/jsPDF') + '\n' +
                   en_linea(leer(os.path.join(vendor, 'jspdf.plugin.autotable.min.js')), 'jsPDF-AutoTable 3.8.2 (MIT) — https://github.com/simonbengtsson/jsPDF-AutoTable') + '\n' +
                   en_linea(iniciales, 'Fórmulas del libro, para la primera vez. PRIVADO: no lo publiques.'))

    leeme = leer(os.path.join(AQUI, 'LEEME - Cómo usar.txt')).replace('\n', '\r\n')
    aviso = 'Aqui la calculadora guarda tus datos. No borres esta carpeta.\r\nCuando la calculadora te pida una carpeta, elige esta («datos»).\r\n'

    os.makedirs(salida, exist_ok=True)
    destino = os.path.join(salida, 'calculadora-sanfon.zip')
    with zipfile.ZipFile(destino, 'w', zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        z.writestr(CARPETA + '/', '')
        z.writestr(f'{CARPETA}/{NOMBRE_HTML}', html.encode('utf-8'))
        # Con BOM y saltos de Windows, para que el Bloc de notas muestre bien los acentos.
        z.writestr(f'{CARPETA}/LEEME - Cómo usar.txt', '﻿'.encode('utf-8') + leeme.encode('utf-8'))
        z.writestr(f'{CARPETA}/datos/', '')
        z.writestr(f'{CARPETA}/datos/AQUI VAN TUS DATOS.txt', aviso.encode('utf-8'))
    print(f'Listo: {destino} ({os.path.getsize(destino) // 1024} KB)')


if __name__ == '__main__':
    main()
