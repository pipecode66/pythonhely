"""Script de pipeline cross-platform."""

import os
import subprocess
import sys
import webbrowser
from pathlib import Path

def run_command(command, env=None):
    """Ejecutar comando y mostrar salida en tiempo real."""
    try:
        subprocess.run(command, shell=True, check=True, env=env)
        return True
    except subprocess.CalledProcessError:
        print(f"Error ejecutando: {command}")
        return False

def main():
    """Función principal del pipeline."""
    # Determinar Poetry command según OS
    poetry_cmd = "poetry.exe" if sys.platform == "win32" else "poetry"
    
    # Instalar dependencias
    print("📦 Instalando dependencias...")
    if not run_command(f"{poetry_cmd} install"):
        return False
    
    # Ejecutar tests con cobertura
    print("\n🧪 Ejecutando tests...")
    if not run_command(f"{poetry_cmd} run pytest"):
        return False
    
    # Ejecutar tests BDD
    print("\n🥒 Ejecutando tests BDD...")
    os.makedirs("reports", exist_ok=True)
    if not run_command(f"{poetry_cmd} run behave -f html -o reports/behave_report.html"):
        return False
    
    print("\n✨ Pipeline completado exitosamente!")
    
    # Abrir reporte de cobertura si está disponible
    coverage_path = Path("htmlcov/index.html")
    if coverage_path.exists():
        print("\n📊 Abriendo reporte de cobertura...")
        webbrowser.open(coverage_path.absolute().as_uri())
    
    # Abrir reporte de Behave si está disponible
    behave_path = Path("reports/behave_report.html")
    if behave_path.exists():
        print("📊 Abriendo reporte de Behave...")
        webbrowser.open(behave_path.absolute().as_uri())
    
    return True

if __name__ == "__main__":
    sys.exit(0 if main() else 1)