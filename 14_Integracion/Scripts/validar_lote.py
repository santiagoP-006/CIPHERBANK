from pathlib import Path
import json
import hashlib
from getpass import getpass

from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import padding
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.exceptions import InvalidSignature


BASE = Path(
    r"C:\Users\spati\Desktop\Universidad\Quinto Semestre\Criptografia\Corte3\CIPHERBANK"
)

SALIDA = BASE / "12_Cifrado" / "Salida"
DESCIFRADO = BASE / "12_Cifrado" / "Descifrado"

MANIFIESTO = BASE / "13_Firmas" / "Manifiestos" / "manifiesto.json"
FIRMA = BASE / "13_Firmas" / "Firmas" / "firma_banco_A.bin"

PUBLICA_A = BASE / "04_Claves" / "Banco_A" / "Firma" / "publica_banco_A.pem"
PRIVADA_B = BASE / "04_Claves" / "Sucursal_B" / "Cifrado" / "privada_sucursal_B.pem"

REGISTRO = BASE / "14_Integracion" / "Resultados" / "lotes_procesados.json"


def sha256(datos):
    return hashlib.sha256(datos).hexdigest()


def main():
    # Leer manifiesto y firma
    datos_manifiesto = MANIFIESTO.read_bytes()
    manifiesto = json.loads(datos_manifiesto)

    firma = FIRMA.read_bytes()

    # 1. Verificar firma del Banco A
    clave_publica_a = serialization.load_pem_public_key(
        PUBLICA_A.read_bytes()
    )

    clave_publica_a.verify(
        firma,
        datos_manifiesto,
        padding.PSS(
            mgf=padding.MGF1(hashes.SHA256()),
            salt_length=32
        ),
        hashes.SHA256()
    )

    print("1. Firma digital valida.")

    # 2. Verificar hash del archivo cifrado
    cifrado = (SALIDA / "contenido_cifrado.bin").read_bytes()

    if sha256(cifrado).upper() != manifiesto["hash_archivo"].upper():
        raise ValueError("El archivo cifrado fue modificado.")

    print("2. Integridad del archivo cifrado verificada.")

    # 3. Comprobar que el lote no se haya procesado
    lote_id = manifiesto["lote_id"]

    if REGISTRO.exists():
        procesados = json.loads(REGISTRO.read_text(encoding="utf-8"))
    else:
        procesados = []

    if lote_id in procesados:
        raise ValueError("Lote rechazado: posible repeticion.")

    # 4. Recuperar la clave AES
    contrasena = getpass("Contraseña de la sucursal B: ")

    clave_privada_b = serialization.load_pem_private_key(
        PRIVADA_B.read_bytes(),
        password=contrasena.encode("utf-8")
    )

    clave_protegida = (SALIDA / "clave_aes_protegida.bin").read_bytes()

    clave_aes = clave_privada_b.decrypt(
        clave_protegida,
        padding.OAEP(
            mgf=padding.MGF1(hashes.SHA256()),
            algorithm=hashes.SHA256(),
            label=None
        )
    )

    # 5. Descifrar y autenticar con AES-GCM
    nonce = (SALIDA / "nonce.bin").read_bytes()
    metadatos = json.loads(
        (SALIDA / "metadatos.json").read_text(encoding="utf-8")
    )

    aad = metadatos["aad"].encode("utf-8")

    original = AESGCM(clave_aes).decrypt(
        nonce,
        cifrado,
        aad
    )

    print("3. Descifrado y autenticacion AES-GCM correctos.")

    # 6. Comprobar hash del archivo original
    if sha256(original).upper() != manifiesto["hash_original"].upper():
        raise ValueError("El contenido original no coincide.")

    print("4. Hash del archivo original verificado.")

    # 7. Guardar el resultado
    DESCIFRADO.mkdir(parents=True, exist_ok=True)

    archivo = DESCIFRADO / "ordenes_integradas.csv"
    archivo.write_bytes(original)

    # Registrar el lote solamente después de validar todo
    procesados.append(lote_id)

    REGISTRO.parent.mkdir(parents=True, exist_ok=True)
    REGISTRO.write_text(
        json.dumps(procesados, indent=4),
        encoding="utf-8"
    )

    print("5. Lote aceptado y registrado.")
    print("Archivo recuperado:", archivo)


if __name__ == "__main__":
    try:
        main()
    except InvalidSignature:
        print("RECHAZADO: firma digital invalida.")
    except Exception as error:
        print("RECHAZADO:", error)