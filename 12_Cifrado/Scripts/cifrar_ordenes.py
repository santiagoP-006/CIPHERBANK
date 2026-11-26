from pathlib import Path
import os
import json
import hashlib
from datetime import datetime, timezone

from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import padding
from cryptography.hazmat.primitives.ciphers.aead import AESGCM


BASE = Path(
    r"C:\Users\spati\Desktop\Universidad\Quinto Semestre\Criptografia\Corte3\CIPHERBANK"
)

ENTRADA = BASE / "12_Cifrado" / "Entrada" / "ordenes_bancarias.csv"
SALIDA = BASE / "12_Cifrado" / "Salida"

CLAVE_PUBLICA_B = (
    BASE / "04_Claves" / "Sucursal_B" / "Cifrado" / "publica_sucursal_B.pem"
)

# Identificador único del lote de prueba
LOTE_ID = "LOTE-001"

def calcular_sha256(datos):
    return hashlib.sha256(datos).hexdigest()


def main():
    SALIDA.mkdir(parents=True, exist_ok=True)

    # 1. Leer las órdenes bancarias
    datos = ENTRADA.read_bytes()

    # 2. Cargar la llave pública de la sucursal B
    clave_publica = serialization.load_pem_public_key(
        CLAVE_PUBLICA_B.read_bytes()
    )

    # 3. Generar una clave AES-256 y un nonce nuevo
    clave_aes = AESGCM.generate_key(bit_length=256)
    nonce = os.urandom(12)

    # 4. Preparar datos autenticados adicionales
    aad = f"CIPHERBANK|{LOTE_ID}|AES-256-GCM".encode("utf-8")

    # 5. Cifrar las órdenes con AES-256-GCM
    cifrado = AESGCM(clave_aes).encrypt(nonce, datos, aad)

    # 6. Proteger la clave AES con RSA-3072-OAEP
    clave_protegida = clave_publica.encrypt(
        clave_aes,
        padding.OAEP(
            mgf=padding.MGF1(algorithm=hashes.SHA256()),
            algorithm=hashes.SHA256(),
            label=None
        )
    )

    # 7. Guardar los archivos resultantes
    (SALIDA / "contenido_cifrado.bin").write_bytes(cifrado)
    (SALIDA / "clave_aes_protegida.bin").write_bytes(clave_protegida)
    (SALIDA / "nonce.bin").write_bytes(nonce)

    # 8. Crear metadatos del lote
    metadatos = {
        "lote_id": LOTE_ID,
        "algoritmo_cifrado": "AES-256-GCM",
        "algoritmo_proteccion_clave": "RSA-3072-OAEP-SHA256",
        "fecha_utc": datetime.now(timezone.utc).isoformat(),
        "archivo_original": ENTRADA.name,
        "aad": aad.decode("utf-8"),
        "sha256_original": calcular_sha256(datos)
    }

    (SALIDA / "metadatos.json").write_text(
        json.dumps(metadatos, indent=4, ensure_ascii=False),
        encoding="utf-8"
    )

    print("Cifrado completado correctamente.")
    print("Lote:", LOTE_ID)
    print("SHA-256 original:", calcular_sha256(datos))
    print("Archivos guardados en:", SALIDA)


if __name__ == "__main__":
    main()