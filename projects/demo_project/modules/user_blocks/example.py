from sdk.decorators import register_block

@register_block("hello", meta={"label":"Hello","category":"Example","fields":[{"type":"text","name":"name","label":"Name"}]})
def hello_block(context, params):
    name = params.get("name","world")
    return f"Hello, {name}!"
