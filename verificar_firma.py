from Crypto.PublicKey import RSA
from Crypto.Signature import pss
from Crypto.Hash import SHA256

# verifica que SHA256SUMS.txt no fue alterado usando la firma de MediSoft
if __name__ == '__main__':
    with open("SHA256SUMS.txt", "rb") as f:
        contenido = f.read()
    with open("SHA256SUMS.sig", "rb") as f:
        firma = f.read()
    with open("medisoft_pub.pem", "rb") as f:
        clave_pub = RSA.import_key(f.read())

    digest = SHA256.new(contenido)

    try:
        pss.new(clave_pub).verify(digest, firma)
        print("Firma VALIDA: el manifiesto es autentico y no fue modificado.")
    except (ValueError, TypeError):
        print("Firma INVALIDA: el manifiesto fue alterado o la firma no corresponde.")
    