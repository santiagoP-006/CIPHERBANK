

\# CIPHERBANK - Arquitectura criptográfica final



\## 1. Descripción general



CIPHERBANK es un sistema de protección de órdenes bancarias mediante mecanismos criptográficos. Su objetivo es garantizar la confidencialidad, integridad y autenticidad de la información intercambiada entre Banco A y Sucursal B.



El sistema utiliza cifrado simétrico, cifrado asimétrico, funciones hash y firmas digitales.



\## 2. Arquitectura del sistema



El sistema está compuesto por dos entidades:



\- \*\*Banco A:\*\* genera las órdenes bancarias, cifra la información y firma digitalmente el manifiesto.

\- \*\*Sucursal B:\*\* verifica la firma, comprueba la integridad, recupera la clave AES y descifra las órdenes.



\## 3. Algoritmos implementados



| Algoritmo | Función |

|---|---|

| AES-256-GCM | Cifrado y autenticación de las órdenes. |

| RSA-3072-OAEP-SHA256 | Protección de la clave AES. |

| RSA-3072-PSS-SHA256 | Firma y verificación del manifiesto. |

| SHA-256 | Comprobación de integridad mediante hashes. |



\## 4. Flujo de funcionamiento



\### 4.1. Generación de órdenes



Banco A prepara las órdenes bancarias en un archivo CSV.



\### 4.2. Cifrado de información



El sistema genera una clave AES-256 y un nonce de 12 bytes. Utiliza AES-GCM para cifrar y autenticar el contenido.



\### 4.3. Protección de la clave



La clave AES se cifra con la llave pública RSA de Sucursal B mediante RSA-OAEP.



\### 4.4. Generación del manifiesto



Se crea un manifiesto JSON con la identificación del lote, los algoritmos utilizados y los hashes del archivo cifrado y del archivo original.



\### 4.5. Firma digital



Banco A firma el manifiesto mediante RSA-PSS. Sucursal B utiliza la llave pública de Banco A para verificar su autenticidad.



\### 4.6. Validación y descifrado



Sucursal B verifica la firma, comprueba el hash del archivo cifrado, recupera la clave AES y descifra la información.



Finalmente, compara el hash del contenido recuperado con el registrado en el manifiesto.



\### 4.7. Control de repetición



El sistema consulta un registro local de lotes procesados para rechazar identificadores que ya fueron aceptados anteriormente.



\## 5. Archivos principales



| Archivo | Función |

|---|---|

| contenido\_cifrado.bin | Contiene las órdenes cifradas. |

| clave\_aes\_protegida.bin | Contiene la clave AES protegida con RSA. |

| nonce.bin | Contiene el nonce utilizado por AES-GCM. |

| metadatos.json | Contiene información del proceso de cifrado. |

| manifiesto.json | Identifica el lote y almacena los hashes. |

| firma\_banco\_A.bin | Contiene la firma digital del manifiesto. |

| ordenes\_integradas.csv | Contiene las órdenes recuperadas después de la validación. |



\## 6. Controles de seguridad



\- Confidencialidad mediante AES-256-GCM.

\- Protección de la clave AES mediante RSA-OAEP.

\- Autenticidad del emisor mediante RSA-PSS.

\- Integridad mediante SHA-256 y autenticación AES-GCM.

\- Detección de modificaciones en archivos y manifiestos.

\- Rechazo de lotes previamente procesados.



\## 7. Consideraciones y limitaciones



CIPHERBANK es una implementación académica y experimental.



El registro de lotes utiliza un archivo JSON local. No ofrece garantías transaccionales frente a ejecuciones concurrentes.



Los certificados utilizados son autofirmados y no representan una infraestructura de confianza certificada.



La solución demuestra los mecanismos criptográficos, pero requiere controles adicionales para utilizarse en un entorno bancario real.

