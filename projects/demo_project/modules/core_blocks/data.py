import hashlib
import pandas as pd
from sdk.decorators import register_block

def file_hash(path: str):
    h = hashlib.md5()
    with open(path, "rb") as f:
        while chunk := f.read(8192):
            h.update(chunk)
    return h.hexdigest()

@register_block(
    "import_csv",
    meta={
        "label": "Import CSV",
        "category": "Data",
        "fields": [
            {"type": "text", "name": "path", "label": "CSV path"},
            {"type": "select", "name": "mode", "label": "Mode", "options": ["cache", "reload", "auto"], "default": "cache"}
        ]
    }
)
def import_csv_block(context, params):
    path = params["path"]
    mode = params.get("mode", "cache")
    cache_key = f"csv::{path}"

    if mode == "reload":
        df = pd.read_csv(path)
        context[cache_key] = {"data": df, "hash": file_hash(path)}
    elif mode == "cache":
        if cache_key not in context:
            df = pd.read_csv(path)
            context[cache_key] = {"data": df, "hash": file_hash(path)}
        df = context[cache_key]["data"]
    else: # auto
        file_h = file_hash(path)
        if (cache_key not in context) or (context[cache_key]["hash"] != file_h):
            df = pd.read_csv(path)
            context[cache_key] = {"data": df, "hash": file_h}
        df = context[cache_key]["data"]

    return df
