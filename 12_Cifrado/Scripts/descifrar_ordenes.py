from pathlib import Path
import json
import hashlib
from getpass import getpass

from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric import padding
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.ciphers.aead import AESGCM


BASE = Path(
    r"C:\Users\spati\Desktop\Universidad\Quinto Semestre\Criptografia\Corte3\CIPHERBANK"
)

ENTRADA = BASE / "12_Cifrado" / "Salida"
SALIDA = BASE / "12_Cifrado" / "Descifrado"

CLAVE_PRIVADA_B = (
    BASE / "04_Claves" / "Sucursal_B" / "Cifrado" / "privada_sucursal_B.pem"
)


def calcular_sha256(datos):
    return hashlib.sha256(datos).hexdigest()


def main():
    SALIDA.mkdir(parents=True, exist_ok=True)

    # 1. Leer los archivos recibidos
    cifrado = (ENTRADA / "contenido_cifrado.bin").read_bytes()
    clave_protegida = (ENTRADA / "clave_aes_protegida.bin").read_bytes()
    nonce = (ENTRADA / "nonce.bin").read_bytes()

    metadatos = json.loads(
        (ENTRADA / "metadatos.json").read_text(encoding="utf-8")
    )

    # 2. Solicitar la contraseña de la llave privada
    contrasena = getpass("Contraseña de la llave privada de B: ")

    # 3. Cargar la llave privada
    clave_privada = serialization.load_pem_private_key(
        CLAVE_PRIVADA_B.read_bytes(),
        password=contrasena.encode("utf-8")
    )

    # 4. Recuperar la clave AES mediante RSA-OAEP
    clave_aes = clave_privada.decrypt(
        clave_protegida,
        padding.OAEP(
            mgf=padding.MGF1(algorithm=hashes.SHA256()),
            algorithm=hashes.SHA256(),
            label=None
        )
    )

    # 5. Recuperar los datos autenticados
    aad = metadatos["aad"].encode("utf-8")

    # 6. Descifrar y verificar AES-GCM
    datos = AESGCM(clave_aes).decrypt(nonce, cifrado, aad)

    # 7. Comprobar el hash del archivo original
    hash_recibido = calcular_sha256(datos)
    hash_original = metadatos["sha256_original"]

    if hash_recibido != hash_original:
        raise ValueError("El hash no coincide. Archivo rechazado.")

    # 8. Guardar las órdenes recuperadas
    archivo_salida = SALIDA / "ordenes_recuperadas.csv"
    archivo_salida.write_bytes(datos)

    print("Descifrado completado correctamente.")
    print("Lote:", metadatos["lote_id"])
    print("Hash verificado correctamente.")
    print("Archivo recuperado:", archivo_salida)


if __name__ == "__main__":
    try:
        main()
    except Exception as error:
        print("OPERACIÓN RECHAZADA:", error)