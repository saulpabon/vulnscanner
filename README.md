
---

# 🛡️ vuln-scanner

![Python](https://img.shields.io/badge/python-3.x-blue.svg)
![Estado](https://img.shields.io/badge/estado-en%20desarrollo-orange.svg)



Escáner de vulnerabilidades estático (SAST), ligero y rápido, escrito en Python. Diseñado para auditar repositorios locales y árboles de archivos en busca de filtraciones de información sensible y malas prácticas de codificación mediante un motor de análisis léxico personalizado.

**Aviso de Responsabilidad:** Esta herramienta está diseñada estrictamente para uso educativo, auditorías de código propio y pruebas en sistemas donde exista autorización explícita.

## Modalidades

Por el momento, el escáner se encuentra en sus primeras versiones. Está siendo desarrollado como un proyecto personal, actualmente cuenta con las siguientes capacidades:

* ⚙️ **Motor de Expresiones Regulares (Regex):** Análisis de código fuente línea por línea para la identificación de patrones inseguros, sin depender de motores externos.
* 🗂️ **Reglas Personalizables (`rules.json`):** El comportamiento del escáner es completamente modular. Puedes agregar, editar o eliminar expresiones regulares en el archivo `rules.json` para adaptarlo a nuevos lenguajes de programación o vectores de ataque.
* 🔍 **Detección de Secretos Hardcodeados:** Identificación de variables estáticas que contienen contraseñas, tokens y claves de API expuestas directamente en el código.
* ⚠️ **Detección de Funciones Peligrosas:** Identificación de prácticas inseguras (ej. uso de `os.system` en Python) que pueden derivar en vulnerabilidades críticas como la inyección de comandos.
* ⚡ **Escaneo Local:** Análisis recursivo y rápido de archivos individuales o directorios completos sin necesidad de enviar tu código a servidores externos.

## 🛠️ Instalación

Clona el repositorio en tu máquina local y configura el entorno virtual para su ejecución segura:

```bash
# 1. Clona el repo
git clone https://github.com/saulpabon/vulnscanner
cd vulnscanner

# 2. Crea y activa el entorno de Python
python -m venv venv
source venv/bin/activate  # En Windows se usa: .\venv\Scripts\activate

# 3. Instalar la herramienta y sus dependencias
pip install -e .

```

## 💻 Uso

Una vez instalado y con el entorno virtual activado, puedes ejecutar el escáner utilizando su interfaz de línea de comandos (CLI):

**Escanear un archivo específico:**

```bash
python -m src.scanner.cli scan --path archivo_a_analizar.py --output reporte.json

```

**Escanear un directorio completo recursivamente:**

```bash
# Asegurate de estar ya en el directorio que deseas escanear
python -m src.scanner.cli scan --path . --output reporte_completo.json

```

---

*De mis primeros proyectos en este sitio, I hope its useful*