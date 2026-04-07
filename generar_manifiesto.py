import hashlib
import os
import sys

MANIFIESTO = "SHA256SUMS.txt"

def sha256_de_archivo(ruta):
    h = hashlib.sha256()
    with open(ruta, "rb") as f:
        for bloque in iter(lambda: f.read(65536), b""):
            h.update(bloque)
    return h.hexdigest()

def agregar_hashes(rutas):
    with open(MANIFIESTO, "a") as f:
        for ruta in rutas:
            if not os.path.isfile(ruta):
                print(f"  no existe: {ruta}")
                continue
            digest = sha256_de_archivo(ruta)
            nombre = os.path.basename(ruta)
            f.write(f"{digest}  {nombre}\n")
            print(f"  {nombre}: {digest}")
    print(f"\nManifiesto guardado en {MANIFIESTO}")

# crea archivos de prueba si no existen
def crear_archivos_demo():
    archivos = [
        ("medisoft_installer.bin", b"MediSoft installer v2.1.0"),
        ("config_defaults.json", b'{"version": "2.1.0", "log_level": "info"}'),
        ("diagnostico_modulo.dll", b"\x00\x01\x02MediSoft DLL"),
        ("licencia.txt", b"Licencia MediSoft S.A. - Solo uso hospitalario"),
        ("checksums_anteriores.dat", b"v2.0.0:abcdef1234  v2.0.9:fedcba9876"),
    ]
    nombres = []
    for nombre, contenido in archivos:
        if not os.path.exists(nombre):
            with open(nombre, "wb") as f:
                f.write(contenido)
        nombres.append(nombre)
    return nombres


if __name__ == '__main__':
    if len(sys.argv) > 1:
        rutas = sys.argv[1:]
    else:
        print("Creando archivos de demo...")
        rutas = crear_archivos_demo()

    agregar_hashes(rutas)
