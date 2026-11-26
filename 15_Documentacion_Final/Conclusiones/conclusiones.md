# CIPHERBANK - Conclusiones finales

## 1. Conclusiones

El desarrollo de CIPHERBANK permitió implementar un sistema de protección de órdenes bancarias mediante diferentes mecanismos criptográficos.

- **Confidencialidad y autenticación:** Se comprobó que el cifrado `AES-256-GCM` permite proteger la confidencialidad de la información y detectar modificaciones en los datos cifrados.
- **Protección de clave:** La implementación de `RSA-3072-OAEP` permitió proteger la clave AES y garantizar que únicamente la entidad receptora autorizada pudiera recuperarla mediante su clave privada.
- **Autenticidad del emisor:** El uso de `RSA-3072-PSS` permitió incorporar firmas digitales para verificar la autenticidad del emisor y detectar modificaciones en el manifiesto.
- **Verificación de integridad:** La función `SHA-256` permitió comprobar la integridad de los archivos mediante la comparación de sus valores hash.

La integración de estos mecanismos permitió construir un proceso completo de envío, validación y recuperación de órdenes bancarias. Las pruebas también demostraron la capacidad del sistema para rechazar archivos modificados, firmas inválidas y lotes previamente procesados.

## 2. Objetivos alcanzados

- Implementación de cifrado simétrico y asimétrico.
- Generación y administración de claves criptográficas.
- Protección de claves AES mediante RSA-OAEP.
- Implementación de firmas digitales RSA-PSS.
- Verificación de integridad mediante SHA-256.
- Integración de los mecanismos criptográficos en un flujo automatizado.
- Implementación de controles básicos contra la repetición de lotes.
- Ejecución de pruebas exitosas y fallidas.

## 3. Limitaciones identificadas

> **Nota:** CIPHERBANK corresponde a un prototipo académico y no está preparado para operar en una infraestructura bancaria real.

- **Persistencia local:** El registro de lotes se almacena localmente en un archivo JSON y requiere mecanismos adicionales para garantizar la seguridad ante ejecuciones simultáneas.
- **Certificados autofirmados:** Los certificados utilizados no cuentan con una Autoridad Certificadora (CA) que valide formalmente la identidad de las entidades.
- **Falta de controles de producción:** Se requieren mecanismos adicionales de auditoría, respaldo, control de acceso y administración de claves para un entorno de producción.

## 4. Mejoras futuras

- Implementar una infraestructura de clave pública (PKI).
- Incorporar almacenamiento seguro de claves privadas (ej. HSM o Key Vault).
- Implementar una base de datos para el registro de transacciones.
- Añadir controles de acceso y autenticación de usuarios.
- Implementar registros de auditoría protegidos.
- Fortalecer la protección contra ataques de repetición.
- Automatizar la generación de reportes de seguridad.

## 5. Conclusión general

CIPHERBANK permitió demostrar la aplicación práctica de los principales mecanismos de criptografía moderna en un escenario de intercambio de información bancaria.

La combinación de **AES-GCM**, **RSA-OAEP**, **RSA-PSS** y **SHA-256** proporcionó una solución integrada para proteger la confidencialidad, integridad y autenticidad de las órdenes. El proyecto cumplió su propósito académico y permitió comprender la importancia de combinar diferentes mecanismos criptográficos para construir sistemas de comunicación segura.