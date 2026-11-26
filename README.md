# CIPHERBANK
## Guía de reproducción de pruebas

Este documento describe el procedimiento para ejecutar las pruebas de CIPHERBANK después de la sustentación. El objetivo es comprobar el cifrado, la validación criptográfica, la recuperación de órdenes y la detección de archivos modificados o lotes repetidos.

---

## 1. Requisitos

- Windows 11.
- Python 3.13.
- Biblioteca `cryptography`.
- OpenSSL 3.x.
- PowerShell.

El proyecto utiliza AES-256-GCM para cifrar y autenticar los archivos, RSA-OAEP-SHA256 para proteger la clave AES, RSA-PSS-SHA256 para verificar la firma digital y SHA-256 para comprobar los hashes.

## 2. Ubicación del proyecto

Abrir PowerShell y ejecutar:

```powershell
$base = "C:\Users\spati\Desktop\Universidad\Quinto Semestre\Criptografia\Corte3\CIPHERBANK"

cd $base
```

Verificar que la carpeta del proyecto exista:

```powershell
Test-Path $base
```

El resultado esperado es:

```text
True
```

## 3. Preparación de las pruebas

Antes de ejecutar las pruebas, verificar que existan los siguientes archivos:

| Archivo | Ubicación |
|---|---|
| Archivo original | `12_Cifrado\Entrada\ordenes_bancarias.csv` |
| Archivo cifrado | `12_Cifrado\Salida\contenido_cifrado.bin` |
| Clave AES protegida | `12_Cifrado\Salida\clave_aes_protegida.bin` |
| Nonce | `12_Cifrado\Salida\nonce.bin` |
| Metadatos | `12_Cifrado\Salida\metadatos.json` |
| Manifiesto | `13_Firmas\Manifiestos\manifiesto.json` |
| Firma digital | `13_Firmas\Firmas\firma_banco_A.bin` |
| Script de validación | `14_Integracion\Scripts\validar_lote.py` |

Verificar los archivos:

```powershell
Get-ChildItem "$base\12_Cifrado\Salida"
Get-ChildItem "$base\13_Firmas\Manifiestos"
Get-ChildItem "$base\13_Firmas\Firmas"
```

## 4. Prueba 1. Validación de un lote legítimo

Esta prueba comprueba que el sistema pueda verificar la firma, validar el archivo cifrado, recuperar la clave AES, descifrar las órdenes y aceptar el lote.

### Paso 1. Preparar el registro anti-replay

Si el lote ya fue procesado anteriormente, el sistema lo rechazará por repetición.

Para ejecutar una prueba limpia, eliminar el registro local de lotes procesados, si existe:

```powershell
Remove-Item "$base\14_Integracion\Resultados\lotes_procesados.json" -ErrorAction SilentlyContinue
```

Esta acción reinicia el registro local de la simulación. No elimina las claves ni los archivos cifrados.

### Paso 2. Ejecutar el validador

```powershell
python "$base\14_Integracion\Scripts\validar_lote.py"
```

### Paso 3. Comprobar el resultado

La ejecución debe mostrar un resultado equivalente al siguiente:

```text
1. Firma digital valida.
2. Integridad del archivo cifrado verificada.
3. Descifrado y autenticacion AES-GCM correctos.
4. Hash del archivo original verificado.
5. Lote aceptado y registrado.
```

### Paso 4. Comprobar el archivo recuperado

Verificar que el archivo de órdenes recuperadas exista:

```powershell
Get-ChildItem "$base\12_Cifrado\Descifrado"
```

Abrir el archivo recuperado:

```powershell
Get-Content "$base\12_Cifrado\Descifrado\ordenes_integradas.csv"
```

El archivo debe contener las órdenes originales de prueba.

**Resultado esperado:** el lote es aceptado, las órdenes se recuperan y el lote queda registrado como procesado.

---

## 5. Prueba 2. Detección de un lote repetido

Esta prueba comprueba que CIPHERBANK rechace un lote que ya fue aceptado y registrado.

### Paso 1. Verificar que el lote anterior fue registrado

La prueba 1 debe haberse ejecutado correctamente.

### Paso 2. Ejecutar nuevamente el validador

Sin eliminar el registro de lotes procesados, ejecutar:

```powershell
python "$base\14_Integracion\Scripts\validar_lote.py"
```

### Paso 3. Comprobar el resultado

El sistema debe rechazar el lote e indicar que ya fue procesado.

El mensaje puede variar según la implementación del script, pero debe corresponder al rechazo por repetición.

**Resultado esperado:** el sistema impide que el mismo lote se procese nuevamente.

---

## 6. Prueba 3. Detección de un archivo cifrado modificado

Esta prueba modifica temporalmente el archivo cifrado para comprobar que el sistema detecte una alteración.

### Paso 1. Reiniciar el registro anti-replay

Para evitar que la validación se detenga únicamente por repetición, eliminar el registro local:

```powershell
Remove-Item "$base\14_Integracion\Resultados\lotes_procesados.json" -ErrorAction SilentlyContinue
```

### Paso 2. Crear una copia de seguridad

```powershell
Copy-Item "$base\12_Cifrado\Salida\contenido_cifrado.bin" "$base\14_Integracion\Pruebas_Fallidas\respaldo.bin" -Force
```

### Paso 3. Modificar el archivo cifrado

Agregar temporalmente un byte al archivo:

```powershell
Add-Content "$base\12_Cifrado\Salida\contenido_cifrado.bin" "ALTERACION"
```

Esta modificación se realiza únicamente sobre el archivo cifrado de prueba.

### Paso 4. Ejecutar el validador

```powershell
python "$base\14_Integracion\Scripts\validar_lote.py"
```

### Paso 5. Comprobar el resultado

El sistema debe rechazar el archivo porque su hash no coincide con el valor registrado en el manifiesto.

El mensaje esperado debe indicar que el archivo cifrado fue modificado o que su integridad no pudo verificarse.

**Resultado esperado:** el archivo alterado no es aceptado.

### Paso 6. Restaurar el archivo original

Restaurar el respaldo inmediatamente:

```powershell
Copy-Item "$base\14_Integracion\Pruebas_Fallidas\respaldo.bin" "$base\12_Cifrado\Salida\contenido_cifrado.bin" -Force
```

Comprobar que el archivo haya sido restaurado:

```powershell
Get-FileHash "$base\12_Cifrado\Salida\contenido_cifrado.bin" -Algorithm SHA256
```

El hash debe coincidir con el hash original registrado en el manifiesto.

---

## 7. Restauración del entorno

Después de las pruebas:

1. Restaurar el archivo cifrado original, si se modificó.
2. Verificar el hash del archivo cifrado.
3. No modificar el manifiesto ni la firma digital.
4. Mantener las claves privadas y públicas originales.
5. Eliminar el registro anti-replay únicamente si se desea reiniciar la demostración.

Para reiniciar la prueba positiva:

```powershell
Remove-Item "$base\14_Integracion\Resultados\lotes_procesados.json" -ErrorAction SilentlyContinue
```

El sistema queda preparado para aceptar nuevamente el lote de prueba.

---

## 8. Resultados esperados

| Prueba | Resultado esperado |
|---|---|
| Validación de lote legítimo | Lote aceptado y órdenes recuperadas |
| Repetición del lote | Lote rechazado |
| Modificación del ciphertext | Archivo rechazado por integridad |
| Restauración del ciphertext | Hash original recuperado |

## 9. Conclusión

Las pruebas permiten comprobar el funcionamiento del flujo criptográfico de CIPHERBANK.

La validación de un lote legítimo demuestra la integración de los mecanismos criptográficos. La prueba de repetición evidencia el control de lotes procesados. La modificación del ciphertext permite comprobar que el sistema detecta alteraciones en los archivos.

Estas pruebas se realizan con datos ficticios y en un entorno académico. No representan un sistema bancario de producción.