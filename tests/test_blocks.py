import pytest
from sdk.decorators import NODE_REGISTRY

def test_blocks_registered():
    """
    Ensure that all loaded blocks have the required metadata.
    This test is dynamic: any new core or user block will automatically be validated.
    """
    assert len(NODE_REGISTRY) > 0, "No blocks are registered"

    for name, meta in NODE_REGISTRY.items():
        assert isinstance(meta, dict), f"Metadata for block '{name}' is not a dict"
        assert "name" in meta, f"Block '{name}' missing 'name'"
        assert "category" in meta, f"Block '{name}' missing 'category'"
        assert "ui" in meta, f"Block '{name}' missing 'ui' metadata"

        ui = meta.get("ui", {})
        # optional: check for fields if present
        if "fields" in ui:
            assert isinstance(ui["fields"], list), f"Block '{name}' fields must be a list"
            for field in ui["fields"]:
                assert "type" in field and "name" in field, f"Invalid field in block '{name}'"
