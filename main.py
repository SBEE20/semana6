# Script de ejecución principal - Raíz del proyecto
# Permite ejecutar el programa desde cualquier nivel

import sys
from pathlib import Path

# Agregar la carpeta del proyecto al path
sys.path.insert(0, str(Path(__file__).parent))

# Ejecutar el main del restaurante_app
from restaurante_app.main import main

if __name__ == "__main__":
    main()
