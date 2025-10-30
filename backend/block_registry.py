from typing import Dict, Callable, Any
BLOCKS: Dict[str, Callable[[dict, dict], Any]] = {}
BLOCK_META: Dict[str, dict] = {}

def register_block(name: str, meta: dict):
    def decorator(func):
        if name in BLOCKS:
            raise RuntimeError(f"Block '{name}' is already registered")
        BLOCKS[name] = func
        BLOCK_META[name] = meta
        return func
    return decorator
