import pytest

def test_nodes_endpoint(client):
    """
    Test the /api/nodes endpoint dynamically.
    Ensures at least one node is returned and required keys exist.
    """
    r = client.get("/api/nodes")
    assert r.status_code == 200
    data = r.json()

    # Make sure at least one node exists
    assert len(data) > 0, "No nodes returned from /api/nodes"

    # Validate structure of each node
    for name, node in data.items():
        assert isinstance(node, dict), f"Node '{name}' is not a dict"
        assert "name" in node, f"Node '{name}' missing 'name'"
        assert "category" in node, f"Node '{name}' missing 'category'"
        assert "ui" in node, f"Node '{name}' missing 'ui'"
        if "fields" in node["ui"]:
            assert isinstance(node["ui"]["fields"], list), f"Node '{name}' ui.fields must be a list"
