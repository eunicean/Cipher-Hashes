import hashlib
import os

MANIFIESTO = "SHA256SUMS.txt"

def sha256_de_archivo(ruta):
    h = hashlib.sha256()
    with open(ruta, "rb") as f:
        for bloque in iter(lambda: f.read(65536), b""):
            h.update(bloque)
    return h.hexdigest()


if __name__ == '__main__':
    if not os.path.isfile(MANIFIESTO):
        print(f"No se encontro el manifiesto: {MANIFIESTO}")
        exit(1)

    ok = 0
    fallos = 0

    with open(MANIFIESTO, "r") as f:
        lineas = [l.strip() for l in f if l.strip()]

    for linea in lineas:
        partes = linea.split(None, 1)
        if len(partes) != 2:
            continue
        hash_esperado, nombre = partes

        if not os.path.isfile(nombre):
            print(f"  [FALTA]  {nombre}")
            fallos += 1
            continue

        hash_real = sha256_de_archivo(nombre)
        if hash_real == hash_esperado:
            print(f"  [OK]     {nombre}")
            ok += 1
        else:
            print(f"  [FALLO]  {nombre}")
            print(f"           esperado: {hash_esperado}")
            print(f"           real:     {hash_real}")
            fallos += 1

    print(f"\nResultado: {ok} OK, {fallos} con problemas")
    if fallos > 0:
        print("ALERTA: algunos archivos fueron modificados o estan incompletos.")
    else:
        print("Todos los archivos estan bien.")
