import hashlib
import urllib.request

contrasenas = ["admin", "123456", "hospital", "medisoft2024"]

# calcula sha1 en mayusculas (lo que usa HIBP)
def sha1_upper(texto):
    return hashlib.sha1(texto.encode()).hexdigest().upper()

# calcula sha256 normal
def sha256_hex(texto):
    return hashlib.sha256(texto.encode()).hexdigest()

# consulta HIBP con k-anonymity, solo manda los primeros 5 chars del sha1
def verificar_en_hibp(hash_sha1):
    prefijo = hash_sha1[:5]
    sufijo  = hash_sha1[5:]

    url = f"https://api.pwnedpasswords.com/range/{prefijo}"
    req = urllib.request.Request(url, headers={"User-Agent": "lab-hashes/1.0"})

    with urllib.request.urlopen(req) as resp:
        respuesta = resp.read().decode("utf-8")

    for linea in respuesta.splitlines():
        partes = linea.split(":")
        if partes[0].upper() == sufijo:
            return int(partes[1])
    return 0


if __name__ == '__main__':
    print(f"{'Contraseña':<20} {'SHA-256':<20} {'Filtraciones':>12}")
    print("-" * 56)

    for pwd in contrasenas:
        h256 = sha256_hex(pwd)
        h1   = sha1_upper(pwd)
        count = verificar_en_hibp(h1)
        print(f"{pwd:<20} {h256[:16]}...  {count:>12,}")

