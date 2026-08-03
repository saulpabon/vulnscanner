# 🛡️ [vuln-scanner]

![Python](https://img.shields.io/badge/python-3.x-blue.svg)
![Estado](https://img.shields.io/badge/estado-en%20desarrollo-orange.svg)

Escáner de vulnerabilidades estático, ligero y rápido, escrito en Python. Diseñado para auditar repositorios locales y árboles de archivos en busca de filtraciones de información sensible y configuraciones inseguras.

🚨 **Aviso de Responsabilidad:** Esta herramienta está diseñada estrictamente para uso educativo, auditorías de código propio y pruebas en sistemas donde tienes autorización explícita. 

## Características Actuales

Por el momento, el escáner se encuentra en su primera version, estoy apenas empezando con este proyecto en mi tiempo libre y por ahora es capaz de detectar:
*   🔍 **Leaks de API:** Identificación de claves de API expuestas, tokens y contraseñas hardcodeadas en el código fuente.
*   🛡️ **Brechas de Seguridad Leves:** [Menciona brevemente 1 o 2 cosas más que busque, ej. permisos inseguros, archivos .env expuestos].
*   ⚡ **Escaneo Local:** Análisis rápido de directorios sin necesidad de enviar tu código a servidores externos.

## 🛠️ Instalación

Clona el repo en tu máquina local y correla con python:

```bash
git clone https://github.com/saulpabon/vulnscanner
cd vulnscanner