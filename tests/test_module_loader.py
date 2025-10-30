import os, sys
sys.path.insert(0, os.path.abspath("."))
from backend.core.module_loader import load_all_modules

def test_module_loader_runs():
    modules = load_all_modules(os.path.abspath("projects/demo_project/modules"))
    assert isinstance(modules, list)
    assert len(modules) >= 1
