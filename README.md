# graphflow_unified

A merged prototype combining the simple register_blocks idea with the GraphFlow Cython demo features:
- decorator-based block/node registration
- FastAPI backend serving block metadata and a simple frontend
- security scans (Bandit + pip-audit)
- Watchdog hot-reload for module development
- example core_blocks and user_blocks

## Quickstart

1. Create a venv and activate it
```bash
python -m venv venv
# Windows
venv\Scripts\activate
# macOS / Linux
source venv/bin/activate
```

2. Install deps
```bash
pip install -r requirements.txt
```

3. (Optional) Build Cython modules if you have any:
```bash
# from repo root (example)
# python -m cython_build.setup_cython build_ext --inplace
```

4. Run the app
```bash
python -m backend.main
```

Open http://127.0.0.1:8000/frontend or http://127.0.0.1:8000/ui to view registered nodes.

## Notes
- Modules are loaded from `projects/demo_project/modules/`. Put user modules in `user_blocks/`.
- Each module can optionally include a `requirements.txt` for dependency auditing.
- Bandit scans `.py` and `.pyx` files; pip-audit scans `requirements.txt` if present.
