# Comparación de alternativas

## Cifrado

- RSA directo: no es adecuado para cifrar archivos grandes.
- AES: permite cifrar grandes cantidades de información.
- Decisión: utilizar cifrado híbrido AES + RSA.

## Autenticación

- AES-CBC: necesita mecanismos adicionales de autenticación.
- AES-GCM: proporciona cifrado y autenticación.
- Decisión: utilizar AES-256-GCM.

## Firmas

- HMAC: requiere compartir una clave secreta.
- RSA-PSS: permite verificar firmas mediante una clave pública.
- Decisión: utilizar RSA-PSS.

## Integridad

- SHA-256: permite detectar modificaciones mediante hashes.
- Decisión: utilizar SHA-256 para verificar las órdenes.