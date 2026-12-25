import json

# ── Helper ──────────────────────────────────────────────────────────────────

def create_category(client, name="Electronics", description="Gadgets"):
    return client.post("/categories", json={"name": name, "description": description})

# ── GET /categories ──────────────────────────────────────────────────────────

def test_get_categories_empty(client):
    """Happy path: returns empty list when no categories exist"""
    response = client.get("/categories")
    assert response.status_code == 200
    assert response.get_json() == []

def test_get_categories_with_data(client):
    """Happy path: returns list with created categories"""
    create_category(client)
    response = client.get("/categories")
    data = response.get_json()
    assert response.status_code == 200
    assert len(data) == 1
    assert data[0]["name"] == "Electronics"

# ── GET /categories/<id> ─────────────────────────────────────────────────────

def test_get_category_by_id(client):
    """Happy path: returns category with products key"""
    res = create_category(client)
    category_id = res.get_json()["id"]

    response = client.get(f"/categories/{category_id}")
    data = response.get_json()
    assert response.status_code == 200
    assert data["id"] == category_id
    assert "products" in data

def test_get_category_not_found(client):
    """Error case: returns 404 for non-existent category"""
    response = client.get("/categories/00000000-0000-0000-0000-000000000000")
    assert response.status_code == 404
    assert "error" in response.get_json()

# ── POST /categories ─────────────────────────────────────────────────────────

def test_create_category(client):
    """Happy path: creates category and returns 201"""
    response = create_category(client)
    data = response.get_json()
    assert response.status_code == 201
    assert data["name"] == "Electronics"
    assert "id" in data

def test_create_category_missing_name(client):
    """Error case: returns 400 when name is missing"""
    response = client.post("/categories", json={"description": "No name"})
    assert response.status_code == 400
    assert "error" in response.get_json()

def test_create_category_empty_body(client):
    """Error case: returns 400 when body is empty"""
    response = client.post("/categories", json={})
    assert response.status_code == 400
    assert "error" in response.get_json()

# ── PUT /categories/<id> ─────────────────────────────────────────────────────

def test_update_category(client):
    """Happy path: updates category name and description"""
    res = create_category(client)
    category_id = res.get_json()["id"]

    response = client.put(f"/categories/{category_id}", json={"name": "Fashion"})
    data = response.get_json()
    assert response.status_code == 200
    assert data["name"] == "Fashion"

def test_update_category_not_found(client):
    """Error case: returns 404 for non-existent category"""
    response = client.put(
        "/categories/00000000-0000-0000-0000-000000000000",
        json={"name": "Fashion"}
    )
    assert response.status_code == 404
    assert "error" in response.get_json()

def test_update_category_empty_body(client):
    """Error case: returns 400 when body is empty"""
    res = create_category(client)
    category_id = res.get_json()["id"]

    response = client.put(f"/categories/{category_id}", json={})
    assert response.status_code == 400
    assert "error" in response.get_json()

# ── DELETE /categories/<id> ───────────────────────────────────────────────────

def test_delete_category(client):
    """Happy path: deletes category and returns success message"""
    res = create_category(client)
    category_id = res.get_json()["id"]

    response = client.delete(f"/categories/{category_id}")
    data = response.get_json()
    assert response.status_code == 200
    assert "message" in data

def test_delete_category_not_found(client):
    """Error case: returns 404 for non-existent category"""
    response = client.delete("/categories/00000000-0000-0000-0000-000000000000")
    assert response.status_code == 404
    assert "error" in response.get_json()
