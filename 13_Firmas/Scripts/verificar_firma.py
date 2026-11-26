from pathlib import Path

from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import padding
from cryptography.exceptions import InvalidSignature


BASE = Path(
    r"C:\Users\spati\Desktop\Universidad\Quinto Semestre\Criptografia\Corte3\CIPHERBANK"
)

MANIFIESTO = BASE / "13_Firmas" / "Manifiestos" / "manifiesto.json"

FIRMA = BASE / "13_Firmas" / "Firmas" / "firma_banco_A.bin"

CLAVE_PUBLICA = (
    BASE / "04_Claves" / "Banco_A" / "Firma" / "publica_banco_A.pem"
)


def main():
    datos = MANIFIESTO.read_bytes()
    firma = FIRMA.read_bytes()

    clave = serialization.load_pem_public_key(
        CLAVE_PUBLICA.read_bytes()
    )

    try:
        clave.verify(
            firma,
            datos,
            padding.PSS(
                mgf=padding.MGF1(hashes.SHA256()),
                salt_length=32
            ),
            hashes.SHA256()
        )

        print("FIRMA VALIDA: manifiesto autentico.")

    except InvalidSignature:
        print("FIRMA INVALIDA: manifiesto alterado o firma incorrecta.")


if __name__ == "__main__":
    main()