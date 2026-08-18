import click
import json
from pathlib import Path
from .core import run_custom_scan
import os

@click.group()
def main():
    """ Mi primer escaner de vulnerabilidades en Python."""
    pass

@main.command()
@click.option('--path', '-p', default='.', help='Ruta al código a escanear')
@click.option('--output', '-o', default='report.json', help='Archivo de salida')
def scan(path, output):
    """Ejecuta un análisis completo de seguridad."""
    click.echo(f"📂 Escaneando: {path}")
    
    # Llamada al motor principal
    result = run_custom_scan(path)
    
    # Guardar resultado
    with open(output, 'w') as f:
        json.dump(result, f, indent=2)
    
    click.echo(f"✅ Reporte guardado en: {output}")
    click.echo(f"🔍 Vulnerabilidades encontradas: {len(result.get('results', []))}")

if __name__ == "__main__":
    main()