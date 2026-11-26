from pathlib import Path
import json
import hashlib


BASE = Path(
    r"C:\Users\spati\Desktop\Universidad\Quinto Semestre\Criptografia\Corte3\CIPHERBANK"
)

MANIFIESTO = BASE / "13_Firmas" / "Manifiestos" / "manifiesto.json"

ARCHIVO = BASE / "12_Cifrado" / "Salida" / "contenido_cifrado.bin"


def main():
    manifiesto = json.loads(MANIFIESTO.read_text(encoding="utf-8"))

    datos = ARCHIVO.read_bytes()

    hash_actual = hashlib.sha256(datos).hexdigest()
    hash_esperado = manifiesto["hash_archivo"]

    if hash_actual == hash_esperado:
        print("INTEGRIDAD CORRECTA: los hashes coinciden.")
    else:
        print("ERROR: el archivo fue modificado.")


if __name__ == "__main__":
    main()