# Arquitectura criptográfica

## Emisor: Banco A

1. Recibe las órdenes bancarias.
2. Calcula el hash SHA-256 de cada orden.
3. Genera un manifiesto con los identificadores y hashes.
4. Firma el manifiesto con RSA-PSS.
5. Genera una clave AES-256.
6. Cifra las órdenes con AES-256-GCM.
7. Protege la clave AES con RSA-OAEP usando la clave pública del receptor.
8. Envía los archivos cifrados, la clave protegida,
   el nonce, los metadatos y el manifiesto firmado.

## Receptor: Sucursal B

1. Recibe los archivos.
2. Verifica la firma del manifiesto.
3. Comprueba los identificadores y la vigencia del lote.
4. Recupera la clave AES con su clave privada RSA.
5. Descifra las órdenes con AES-256-GCM.
6. Comprueba los hashes.
7. Registra el lote como procesado.

## Resultado

Las órdenes solo se aceptan cuando las verificaciones
criptográficas y de seguridad son satisfactorias.