import subprocess
import json
import sys

def run_bandit_scan(target_path: str) -> dict:
    """
    Ejecuta Bandit sobre el path objetivo y retorna el JSON parseado.
    """
    try:
        # Bandit puede escanear archivos o directorios recursivamente
        cmd = [
            "bandit", 
            "-r", target_path,   # Recursivo
            "-f", "json",        # Formato JSON para parsear fácil
            "--quiet"            # Omite progreso en consola
        ]
        
        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            check=False  # No lanza excepción si encuentra vulns (Bandit devuelve exit code 1)
        )
        
        # Bandit imprime el JSON en stderr cuando usa --quiet, o en stdout.
        # Parseamos la salida estándar (si falla, intentamos con error)
        try:
            data = json.loads(result.stdout)
        except json.JSONDecodeError:
            data = json.loads(result.stderr)
            
        return data
    
    except FileNotFoundError:
        click.echo("❌ Error: 'bandit' no está instalado. Ejecuta: pip install bandit", err=True)
        sys.exit(1)
    except Exception as e:
        click.echo(f"❌ Error: {e}", err=True)
        return {"results": [], "error": str(e)}