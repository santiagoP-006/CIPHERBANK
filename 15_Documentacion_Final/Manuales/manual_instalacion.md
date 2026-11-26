# CIPHERBANK - Manual de instalación y configuración

## 1. Requisitos del sistema

Para ejecutar CIPHERBANK se requiere:

- Sistema operativo Windows 10 o Windows 11 de 64 bits.
- Python 3.13.
- OpenSSL 3.x.
- Visual Studio Code.
- PowerShell 5.1 o superior.
- Conexión a Internet para instalar las dependencias.

## 2. Instalación de herramientas

### 2.1. Python

Descargar Python desde el sitio oficial: [python.org/downloads](https://www.python.org/downloads/)

> **Importante:** Durante la instalación, asegurarse de habilitar la opción **Add Python to PATH**.

Comprobar la instalación ejecutando:

```powershell
python --version

```

### 2.2. OpenSSL

Instalar una versión compatible de OpenSSL 3.x.

Comprobar la instalación:

```powershell
openssl version

```

### 2.3. Visual Studio Code

Descargar desde el sitio oficial: [code.visualstudio.com](https://www.google.com/search?q=https%3A%2F%2Fcode.visualstudio.com%2F)

Se utiliza como entorno de edición de los scripts de Python y archivos de configuración.

## 3. Instalación de dependencias

CIPHERBANK utiliza la biblioteca `cryptography` de Python.

Ejecutar:

```powershell
python -m pip install cryptography

```

Comprobar la instalación:

```powershell
python -m pip show cryptography

```

## 4. Estructura del proyecto

El proyecto organiza sus componentes en los siguientes directorios:

* `04_Claves`: Claves públicas, privadas y certificados.
* `12_Cifrado`: Archivos originales, cifrados y recuperados.
* `13_Firmas`: Manifiestos, firmas y scripts de verificación.
* `14_Integracion`: Validación completa y registro de lotes.
* `15_Documentacion_Final`: Documentación técnica.

## 5. Configuración de claves

El sistema utiliza dos pares de claves RSA independientes:

* **Banco A:** Utiliza su clave privada para firmar manifiestos.
* **Sucursal B:** Utiliza su clave privada para recuperar las claves AES.
* Las claves privadas deben mantenerse protegidas mediante contraseña.
* Las claves públicas se intercambian entre las entidades para permitir la verificación de firmas y la protección de claves AES.

## 6. Ejecución del sistema

Desde PowerShell, definir la ruta base del proyecto:

```powershell
$base = "C:\Users\spati\Desktop\Universidad\Quinto Semestre\Criptografia\Corte3\CIPHERBANK"

```

1. **Ejecutar el cifrado:**
```powershell
python "$base\12_Cifrado\Scripts\cifrar_ordenes.py"

```


2. **Firmar el manifiesto:**
```powershell
python "$base\13_Firmas\Scripts\firmar_manifiesto.py"

```


3. **Verificar la firma:**
```powershell
python "$base\13_Firmas\Scripts\verificar_firma.py"

```


4. **Ejecutar la validación integrada:**
```powershell
python "$base\14_Integracion\Scripts\validar_lote.py"

```



## 7. Recomendaciones de seguridad

* No compartir las claves privadas bajo ninguna circunstancia.
* No almacenar contraseñas quemadas (*hardcoded*) dentro de los scripts.
* Mantener copias de seguridad de las claves.
* Utilizar un nonce diferente para cada cifrado con una misma clave AES.
* Verificar la autenticidad de las claves públicas intercambiadas.
* No modificar un manifiesto después de firmarlo.
* Conservar el registro de lotes procesados para prevenir ataques de repetición.

## 8. Consideraciones

La instalación descrita corresponde al entorno académico utilizado durante el desarrollo de CIPHERBANK.

El sistema requiere que las rutas, claves y archivos de entrada estén correctamente configurados antes de su ejecución.

