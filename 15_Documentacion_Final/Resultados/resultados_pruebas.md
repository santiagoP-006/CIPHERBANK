# CIPHERBANK - Resultados de pruebas

## 1. Objetivo

Evaluar el funcionamiento de los mecanismos criptográficos implementados en CIPHERBANK y comprobar su capacidad para proteger, verificar y recuperar órdenes bancarias.

## 2. Entorno de pruebas

- **Sistema operativo:** Windows 11 de 64 bits.
- **Lenguaje:** Python 3.13.
- **Biblioteca criptográfica:** `cryptography`.
- **Herramienta criptográfica:** OpenSSL 3.x.
- **Entorno de desarrollo:** Visual Studio Code.
- **Herramienta de demostración:** CrypTool 2.1.

## 3. Pruebas realizadas

| Código | Prueba | Resultado |
|---|---|---|
| P01 | Generación de claves RSA | Exitoso |
| P02 | Verificación de claves públicas y privadas | Exitoso |
| P03 | Cifrado AES-256-GCM | Exitoso |
| P04 | Protección de clave AES con RSA-OAEP | Exitoso |
| P05 | Descifrado y autenticación AES-GCM | Exitoso |
| P06 | Generación de firma RSA-PSS | Exitoso |
| P07 | Verificación de firma digital | Exitoso |
| P08 | Verificación de hashes SHA-256 | Exitoso |
| P09 | Validación integrada del lote | Exitoso |
| P10 | Detección de modificación del archivo cifrado | Exitoso |
| P11 | Detección de modificación del manifiesto | Exitoso |
| P12 | Rechazo de repetición de lote | Exitoso |

## 4. Análisis de resultados

Las pruebas permitieron comprobar el funcionamiento de los algoritmos criptográficos seleccionados:

- **AES-256-GCM:** Protegió la confidencialidad de las órdenes y permitió detectar modificaciones en el contenido cifrado mediante el tag de autenticación.
- **RSA-OAEP:** Protegió la clave AES para que únicamente Sucursal B pudiera recuperarla mediante su clave privada.
- **RSA-PSS:** Permitió verificar la autenticidad e integridad del manifiesto firmado por Banco A.
- **SHA-256:** Permitió comparar los archivos originales y cifrados con los valores registrados en el manifiesto.

La validación integrada comprobó la secuencia completa de seguridad, aceptando los lotes válidos y rechazando aquellos que presentaron alteraciones o intentos de repetición.

## 5. Incidencias durante las pruebas

> **Anomalía identificada:** Durante la integración se presentó un fallo en la comparación de hashes debido a inconsistencias entre letras mayúsculas y minúsculas en la cadena hexadecimal.
> 
> **Solución aplicada:** Se normalizaron ambos valores mediante `.lower()` antes de realizar la evaluación booleana. TRas la corrección, el sistema completó el proceso de validación y recuperación de forma satisfactoria.

## 6. Resultado general

Las pruebas realizadas demostraron que CIPHERBANK integra correctamente mecanismos de cifrado simétrico, protección asimétrica de claves, firmas digitales y verificación de integridad.

El sistema cumplió satisfactoriamente con los objetivos establecidos para el laboratorio académico.