import os, site
from .logger import log_info

def activate_project_env(project_path):
    venv_path = os.path.join(project_path, "venv")
    site_packages = os.path.join(venv_path, "Lib", "site-packages")
    if os.path.exists(site_packages):
        site.addsitedir(site_packages)
        log_info(f"Activated venv at {venv_path}")
        return True
    else:
        log_info("No venv found (placeholder).")
        return False
