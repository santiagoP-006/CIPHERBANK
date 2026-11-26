# Algoritmos seleccionados

| Algoritmo | Uso |
|---|---|
| AES-256-GCM | Cifrar las órdenes bancarias |
| RSA-3072-OAEP | Proteger la clave AES |
| RSA-3072-PSS | Firmar digitalmente los manifiestos |
| SHA-256 | Calcular hashes de verificación |

## Parámetros

- AES: clave de 256 bits.
- GCM: nonce de 96 bits y etiqueta de autenticación de 128 bits.
- RSA: claves de 3072 bits.
- OAEP: SHA-256 y MGF1-SHA256.
- PSS: SHA-256, MGF1-SHA256 y salt de 32 bytes.
- SHA-256: resumen de 256 bits.