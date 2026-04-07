import hashlib

# calcula los 4 hashes para un texto dado
def calcular_hashes(texto):
    encoded = texto.encode()
    return {
        "MD5": hashlib.md5(encoded).hexdigest(),
        "SHA-1": hashlib.sha1(encoded).hexdigest(),
        "SHA-256": hashlib.sha256(encoded).hexdigest(),
        "SHA-3/256": hashlib.sha3_256(encoded).hexdigest(),
    }

# cuantos bits son diferentes entre dos hashes (usando XOR)
def contar_bits_distintos(hex1, hex2):
    xor = int(hex1, 16) ^ int(hex2, 16)
    return bin(xor).count('1')


if __name__ == '__main__':
    texto1 = "MediSoft-v2.1.0"
    texto2 = "medisoft-v2.1.0"

    h1 = calcular_hashes(texto1)
    h2 = calcular_hashes(texto2)

    # tabla comparativa
    print(f"{'Algoritmo':<12} {'Bits':>6} {'Hex len':>8}  Hash")
    print("-" * 85)
    bits_por_algo = {"MD5": 128, "SHA-1": 160, "SHA-256": 256, "SHA-3/256": 256}
    for alg in h1:
        print(f"{alg:<12} {bits_por_algo[alg]:>6} {len(h1[alg]):>8}  {h1[alg]}")
    print()
    for alg in h2:
        print(f"{alg:<12} {bits_por_algo[alg]:>6} {len(h2[alg]):>8}  {h2[alg]}")

    # efecto avalancha
    bits_diff = contar_bits_distintos(h1["SHA-256"], h2["SHA-256"])
    print(f"\nBits distintos en SHA-256 (XOR): {bits_diff} / 256  ({bits_diff/256*100:.1f}%)")
    print("Propiedad: efecto avalancha")
