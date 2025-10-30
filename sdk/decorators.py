from functools import wraps
NODE_REGISTRY = {}

def graph_node(name, category=None, icon=None, ui=None):
    def decorator(func):
        NODE_REGISTRY[name] = {
            "name": name,
            "category": category or "Custom",
            "icon": icon,
            "ui": ui or {},
            "function": func,
        }
        @wraps(func)
        def wrapper(*args, **kwargs):
            return func(*args, **kwargs)
        return wrapper
    return decorator

# compatibility alias to match register_blocks style
def register_block(name: str, meta: dict):
    ui = {"fields": meta.get("fields", [])}
    return graph_node(name, category=meta.get("category"), icon=meta.get("icon"), ui=ui)
