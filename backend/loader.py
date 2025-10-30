# simple loader that mirrors register_blocks' behaviour (keeps backwards compatibility)
import importlib, pathlib, os

def load_user_blocks(path="projects/demo_project/modules/user_blocks"):
    p = pathlib.Path(path)
    if not p.exists():
        return
    for file in p.glob("*.py"):
        if file.stem == "__init__": continue
        rel = os.path.relpath(file, os.getcwd()).replace(os.sep, ".")
        module_name = rel[:-3]
        try:
            importlib.import_module(module_name)
        except Exception as e:
            print(f"[LOADER] Failed to import {module_name}: {e}")
