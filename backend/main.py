from fastapi import FastAPI
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from contextlib import asynccontextmanager
import os, sys

# make sure project root is importable
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

from backend.core.project_manager import activate_project_env
from backend.core.module_loader import load_all_modules
from backend.core.reloader import start_reloader
import sdk.decorators  # ensure registry exists

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PROJECT_PATH = os.path.join(BASE_DIR, "projects", "demo_project")
MODULES_DIR = os.path.join(PROJECT_PATH, "modules")

@asynccontextmanager
async def lifespan(app: FastAPI):
    activate_project_env(PROJECT_PATH)
    load_all_modules(MODULES_DIR)
    # start watchdog reloader in background for development
    try:
        start_reloader(MODULES_DIR)
    except Exception as e:
        print("[WARN] Could not start reloader:", e)
    yield

app = FastAPI(title="GraphFlow Unified", lifespan=lifespan)

# serve frontend
app.mount("/frontend", StaticFiles(directory=os.path.join(BASE_DIR, "frontend"), html=True), name="frontend")

@app.get("/api/nodes")
def api_nodes():
    from sdk.decorators import NODE_REGISTRY
    non_callable_nodes = {
        name: {
            k: v for k, v in node.items()
            if not callable(v)
        }
        for name, node in NODE_REGISTRY.items()
    }
    return JSONResponse(non_callable_nodes)

@app.get("/ui", response_class=HTMLResponse)
def ui_page():
    from sdk.decorators import NODE_REGISTRY
    html_nodes = "".join(f"<li>{n['name']} — <em>{n['category']}</em></li>" for n in NODE_REGISTRY.values())
    return f"""
    <html><head><title>GraphFlow Nodes</title></head>
    <body style='font-family:sans-serif; padding:2em'>
      <h1>Registered Nodes</h1>
      <ul>{html_nodes}</ul>
      <p><a href='/api/nodes'>View JSON</a></p>
      <p><a href='/frontend'>Open Frontend</a></p>
    </body></html>
    """

if __name__ == '__main__':
    import uvicorn
    uvicorn.run("backend.main:app", host="127.0.0.1", port=8000, reload=True)
