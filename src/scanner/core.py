import subprocess
import json
import sys
import re
from pathlib import Path

def run_custom_scan(target_path: str) -> dict:
    
    # 1. Cargar json
    rules_file = Path(__file__).parent / "rules.json"
    try:
        with open(rules_file, 'r', encoding='utf-8') as f:
            rules_data = json.load(f)
            rules = rules_data.get("rules", [])
    except Exception as e:
        return {"error": f"No se pudo cargar rules.json: {e}", "results": []}

    target_dir = Path(target_path)
    findings = []

    # 2. Ver si la ruta existe
    if not target_dir.exists():
        return {"error": "La ruta objetivo no existe.", "results": []}

    # 3. Vemos si es un archivo unico o un directorio que debe ser escaneado 
    if target_dir.is_file():
        files_to_scan = [target_dir]
    else:
        files_to_scan = target_dir.rglob('*')
    for filepath in files_to_scan:
        if not filepath.is_file():
            continue
            
        extension = filepath.suffix
        
        # Filtrar las reglas que aplican a esta extensión de archivo
        applicable_rules = [r for r in rules if extension in r.get("extensions", [])]
        if not applicable_rules:
            continue

        # 4. Leer el archivo línea por línea y aplicar las reglas
        try:
            with open(filepath, 'r', encoding='utf-8') as code_file:
                for line_number, line in enumerate(code_file, start=1):
                    for rule in applicable_rules:
                        # Buscar coincidencias usando Regex
                        if re.search(rule["regex"], line):
                            findings.append({
                                "rule_id": rule["id"],
                                "name": rule["name"],
                                "severity": rule["severity"],
                                "file": str(filepath),
                                "line_number": line_number,
                                "code_snippet": line.strip()
                            })
        except UnicodeDecodeError:
            # Ignorar archivos binarios (imágenes, pdfs, etc.)
            pass

    return {
        "scan_type": "custom_regex_engine",
        "total_findings": len(findings),
        "results": findings
    }