from sdk.decorators import register_block

@register_block("uppercase", meta={"label": "Uppercase", "category": "Text", "fields": [{"type":"text","name":"text","label":"Text"}]})
def uppercase_block(context, params):
    t = params.get("text", "")
    return str(t).upper()
