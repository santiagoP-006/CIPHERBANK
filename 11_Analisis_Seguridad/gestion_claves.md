# Gestión de claves

1. Las claves privadas deben permanecer protegidas.
2. Las claves públicas pueden compartirse.
3. Las claves privadas de firma y cifrado deben ser diferentes.
4. La clave AES debe generarse aleatoriamente para cada lote.
5. El nonce GCM debe ser único para cada cifrado con la misma clave.
6. Las claves privadas deben tener copias de seguridad protegidas.
7. Las claves comprometidas deben revocarse y reemplazarse.
8. Las claves públicas deben verificarse mediante huellas digitales
   o certificados autenticados por un canal confiable.

## Consideración

Los certificados autofirmados utilizados en el laboratorio
no garantizan por sí solos la identidad de una persona o entidad.
Su huella digital debe verificarse por un medio independiente.