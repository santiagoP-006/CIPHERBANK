

\# CIPHERBANK - Resultados de pruebas



\## 1. Objetivo



Evaluar el funcionamiento de los mecanismos criptográficos implementados en CIPHERBANK y comprobar su capacidad para proteger, verificar y recuperar órdenes bancarias.



\## 2. Entorno de pruebas



\- Sistema operativo: Windows 11 de 64 bits.

\- Lenguaje: Python 3.13.

\- Biblioteca criptográfica: cryptography.

\- Herramienta criptográfica: OpenSSL 3.x.

\- Entorno de desarrollo: Visual Studio Code.

\- Herramienta de demostración: CrypTool 2.



\## 3. Pruebas realizadas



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



\## 4. Análisis de resultados



Las pruebas permitieron comprobar el funcionamiento de los algoritmos criptográficos seleccionados.



AES-256-GCM protegió la confidencialidad de las órdenes y permitió detectar modificaciones en el contenido cifrado.



RSA-OAEP permitió proteger la clave AES para que únicamente Sucursal B pudiera recuperarla mediante su clave privada.



RSA-PSS permitió verificar la autenticidad e integridad del manifiesto firmado por Banco A.



SHA-256 permitió comparar los archivos originales y cifrados con los valores registrados en el manifiesto.



La validación integrada comprobó la secuencia completa de seguridad y permitió aceptar los lotes válidos y rechazar los que presentaron alteraciones o repetición.



\## 5. Incidencias durante las pruebas



Durante la integración se identificó un problema en la comparación de hashes debido a diferencias entre letras mayúsculas y minúsculas.



Se corrigió la comparación normalizando ambos valores antes de evaluarlos.



Después de la corrección, el sistema completó satisfactoriamente el proceso de validación y recuperación de las órdenes.



\## 6. Resultado general



Las pruebas realizadas demostraron que CIPHERBANK integra correctamente mecanismos de cifrado simétrico, protección asimétrica de claves, firmas digitales y verificación de integridad.



El sistema cumplió los objetivos establecidos para el laboratorio académico.



