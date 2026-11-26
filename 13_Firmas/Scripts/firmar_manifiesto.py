from pathlib import Path
import getpass

from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import padding


BASE = Path(
    r"C:\Users\spati\Desktop\Universidad\Quinto Semestre\Criptografia\Corte3\CIPHERBANK"
)

MANIFIESTO = BASE / "13_Firmas" / "Manifiestos" / "manifiesto.json"

CLAVE_PRIVADA = (
    BASE / "04_Claves" / "Banco_A" / "Firma" / "privada_banco_A.pem"
)

SALIDA = BASE / "13_Firmas" / "Firmas" / "firma_banco_A.bin"


def main():
    datos = MANIFIESTO.read_bytes()

    contrasena = getpass.getpass("Contraseña de Banco A: ")

    clave = serialization.load_pem_private_key(
        CLAVE_PRIVADA.read_bytes(),
        password=contrasena.encode()
    )

    firma = clave.sign(
        datos,
        padding.PSS(
            mgf=padding.MGF1(hashes.SHA256()),
            salt_length=32
        ),
        hashes.SHA256()
    )

    SALIDA.write_bytes(firma)

    print("Firma digital creada correctamente.")
    print("Archivo:", SALIDA)


if __name__ == "__main__":
    main()