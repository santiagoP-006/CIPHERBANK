# Matriz de pruebas

| ID | Prueba | Resultado esperado |
|---|---|---|
| P01 | Cifrar tres órdenes | Cifrado exitoso |
| P02 | Descifrar lote válido | Recuperación correcta |
| P03 | Verificar firma original | Firma válida |
| P04 | Comparar hashes | Hashes coincidentes |
| N01 | Modificar un importe | Rechazo |
| N02 | Utilizar clave AES incorrecta | Rechazo |
| N03 | Alterar archivo cifrado | Rechazo |
| N04 | Utilizar clave pública incorrecta | Firma inválida |
| N05 | Reenviar un lote procesado | Rechazo |
| N06 | Enviar un lote vencido | Rechazo |