import importlib.util, os, sys, glob
from .logger import log_info, log_error, log_module
from .security import bandit_scan, pip_audit_scan
from sdk.decorators import NODE_REGISTRY

def import_compiled_extension_if_exists(module_path, pkg_name):
    for ext in ("*.so", "*.pyd"):
        files = glob.glob(os.path.join(module_path, ext))
        if files:
            compiled_file = files[0]
            spec = importlib.util.spec_from_file_location(f"{pkg_name}.compiled", compiled_file)
            mod = importlib.util.module_from_spec(spec)
            sys.modules[spec.name] = mod
            spec.loader.exec_module(mod)
            log_module(f"Loaded compiled extension: {compiled_file}")
            return True
    return False

def load_all_modules(modules_dir: str):
    NODE_REGISTRY.clear()
    loaded_modules = []

    if not os.path.isdir(modules_dir):
        log_error(f"Modules directory not found: {modules_dir}")
        return loaded_modules

    log_info(f"Scanning modules in {modules_dir}")

    # security scans
    bandit_scan(modules_dir)
    pip_audit_scan(os.path.join(modules_dir, "requirements.txt"))

    # Walk modules dir; treat subfolders with main.py specially
    for root, dirs, files in os.walk(modules_dir):
        for filename in files:
            if not (filename.endswith(".py") or filename.endswith(".pyd") or filename.endswith(".so") or filename.endswith(".pyx")):
                continue

            mod_path = os.path.join(root, filename)
            base_name = os.path.splitext(filename)[0]
            folder_name = os.path.basename(root)

            # if file is named main.py, import as the folder name
            if base_name == "main":
                mod_name = folder_name
            else:
                mod_name = base_name

            try:
                spec = importlib.util.spec_from_file_location(mod_name, mod_path)
                if spec and spec.loader:
                    module = importlib.util.module_from_spec(spec)
                    sys.modules[mod_name] = module
                    spec.loader.exec_module(module)
                    loaded_modules.append(module)
                    log_module(f"Loaded module: {mod_name}")
            except Exception as e:
                log_error(f"Failed to load {mod_name}: {e}")

    log_info(f"Total modules loaded: {len(loaded_modules)}")
    return loaded_modules
