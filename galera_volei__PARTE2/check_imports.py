
# check_imports.py - valida que o pacote app importa sem erros
import importlib, sys
sys.path.insert(0, ".")
mod = importlib.import_module("app.main")
print("FastAPI app object:", getattr(mod, "app", None))
