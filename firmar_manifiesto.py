from Crypto.PublicKey import RSA
from Crypto.Signature import pss
from Crypto.Hash import SHA256

if __name__ == '__main__':
    with open("SHA256SUMS.txt", "rb") as f:
        contenido = f.read()

    digest = SHA256.new(contenido)

    # cargar clave privada y firmar
    with open("medisoft_priv.pem", "rb") as f:
        clave = RSA.import_key(f.read())

    firma = pss.new(clave).sign(digest)

    with open("SHA256SUMS.sig", "wb") as f:
        f.write(firma)

    print(f"Manifiesto firmado")
    print(f"  SHA-256 del manifiesto: {digest.hexdigest()}")
    print(f"  Firma guardada en: SHA256SUMS.sig ({len(firma)} bytes)")
