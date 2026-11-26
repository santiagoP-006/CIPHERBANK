

\# CIPHERBANK - Manual de usuario



\## 1. Introducción



Este manual describe el procedimiento para proteger y recuperar órdenes bancarias mediante CIPHERBANK.



El proceso se divide en dos etapas: envío seguro desde Banco A y recepción y validación en Sucursal B.



\## 2. Operaciones de Banco A



\### 2.1. Preparar las órdenes



Guardar las órdenes bancarias en formato CSV dentro de:



12\_Cifrado/Entrada/



El archivo debe conservar la estructura definida por el sistema.



\### 2.2. Cifrar las órdenes



Ejecutar:



```powershell

python "$base\\12\_Cifrado\\Scripts\\cifrar\_ordenes.py"

```



El sistema genera:



\- Archivo cifrado.

\- Clave AES protegida.

\- Nonce.

\- Metadatos del proceso.



\### 2.3. Firmar el manifiesto



Ejecutar:



```powershell

python "$base\\13\_Firmas\\Scripts\\firmar\_manifiesto.py"

```



Introducir la contraseña de la clave privada de Banco A.



El sistema genera la firma digital del manifiesto.



\## 3. Operaciones de Sucursal B



\### 3.1. Verificar la firma



Ejecutar:



```powershell

python "$base\\13\_Firmas\\Scripts\\verificar\_firma.py"

```



El sistema comprueba que el manifiesto no haya sido modificado y que la firma corresponda a la clave pública de Banco A.



\### 3.2. Validar y descifrar el lote



Ejecutar:



```powershell

python "$base\\14\_Integracion\\Scripts\\validar\_lote.py"

```



Introducir la contraseña de la clave privada de Sucursal B.



El sistema realiza las siguientes verificaciones:



1\. Valida la firma digital.

2\. Comprueba la integridad del archivo cifrado.

3\. Verifica que el lote no haya sido procesado anteriormente.

4\. Recupera la clave AES.

5\. Descifra y autentica la información.

6\. Comprueba el hash del archivo original.

7\. Guarda las órdenes recuperadas y registra el lote.



\## 4. Resultado exitoso



Cuando todas las verificaciones son correctas, se muestra:



1\. Firma digital valida.

2\. Integridad del archivo cifrado verificada.

3\. Descifrado y autenticacion AES-GCM correctos.

4\. Hash del archivo original verificado.

5\. Lote aceptado y registrado.



El archivo recuperado se almacena en:



12\_Cifrado/Descifrado/ordenes\_integradas.csv



\## 5. Resultados de rechazo



CIPHERBANK rechaza los lotes cuando detecta:



\- Firma digital inválida.

\- Modificación del archivo cifrado.

\- Clave privada incorrecta.

\- Fallo de autenticación AES-GCM.

\- Diferencias en el hash original.

\- Identificador de lote previamente procesado.



\## 6. Recomendaciones de uso



\- Verificar los archivos antes de iniciar el proceso.

\- No modificar los archivos cifrados ni el manifiesto firmado.

\- Mantener protegidas las claves privadas.

\- No reutilizar identificadores de lotes.

\- Conservar los registros y evidencias de cada operación.



