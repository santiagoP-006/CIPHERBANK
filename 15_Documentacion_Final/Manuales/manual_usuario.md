# CIPHERBANK - Manual de usuario

## 1. Introducción

Este manual describe el procedimiento para proteger y recuperar órdenes bancarias mediante CIPHERBANK.

El proceso se divide en dos etapas: 
1. Envío seguro desde **Banco A**.
2. Recepción y validación en **Sucursal B**.

## 2. Operaciones de Banco A

### 2.1. Preparar las órdenes

Guardar las órdenes bancarias en formato CSV dentro del directorio:

`12_Cifrado/Entrada/`

> **Nota:** El archivo debe conservar la estructura definida por el sistema.

### 2.2. Cifrar las órdenes

Ejecutar en la consola:

```powershell
python "$base\12_Cifrado\Scripts\cifrar_ordenes.py"
El sistema genera los siguientes artefactos:

Archivo cifrado.

Clave AES protegida.

Nonce.

Metadatos del proceso.

2.3. Firmar el manifiesto
Ejecutar:

PowerShell
python "$base\13_Firmas\Scripts\firmar_manifiesto.py"
El script solicitará introducir la contraseña de la clave privada de Banco A. Al finalizar, se genera la firma digital del manifiesto.

3. Operaciones de Sucursal B
3.1. Verificar la firma
Ejecutar:

PowerShell
python "$base\13_Firmas\Scripts\verificar_firma.py"
El sistema comprueba que el manifiesto no haya sido modificado y que la firma corresponda a la clave pública de Banco A.

3.2. Validar y descifrar el lote
Ejecutar:

PowerShell
python "$base\14_Integracion\Scripts\validar_lote.py"
El script solicitará la contraseña de la clave privada de Sucursal B. A continuación, el sistema ejecuta de forma automatizada los siguientes pasos:

Valida la firma digital.

Comprueba la integridad del archivo cifrado.

Verifica que el lote no haya sido procesado anteriormente.

Recupera la clave AES.

Descifra y autentica la información.

Comprueba el hash del archivo original.

Guarda las órdenes recuperadas y registra el lote en la base local.

4. Resultado exitoso
Cuando todas las verificaciones son correctas, la consola mostrará el siguiente flujo de confirmación:

Plaintext
1. Firma digital válida.
2. Integridad del archivo cifrado verificada.
3. Descifrado y autenticación AES-GCM correctos.
4. Hash del archivo original verificado.
5. Lote aceptado y registrado.
El archivo final recuperado se almacena en:

12_Cifrado/Descifrado/ordenes_integradas.csv

5. Resultados de rechazo
CIPHERBANK rechazará automáticamente el procesamiento de un lote si detecta cualquiera de las siguientes anomalías:

Firma digital inválida o inconsistente.

Modificación o alteración del archivo cifrado.

Clave privada incorrecta o fallo de contraseña.

Fallo de autenticación en la etiqueta MAC de AES-GCM.

Diferencias en el hash del contenido original.

Identificador de lote previamente procesado (prevención de ataques de repetición).

6. Recomendaciones de uso
Verificar la validez de los archivos de entrada antes de iniciar el flujo de ejecución.

No modificar ni editar manualmente los archivos cifrados ni el manifiesto tras la firma.

Mantener estrictamente protegidas las claves privadas y sus respectivas contraseñas.

Asegurar que no se reutilicen identificadores de lotes en ejecuciones consecutivas.

Conservar los registros (logs) y evidencias de salida tras cada operación.