def test_get_labs_api(client, app):
    """Test the /api/v1/labs endpoint."""
    from app import db
    from app.models.lab import Lab
    db.session.add(Lab(name="API Lab", code="API-1", location="Online", address="Web"))
    db.session.commit()

    response = client.get('/api/v1/labs')
    assert response.status_code == 200
    assert response.is_json
    assert response.json[0]['name'] == "API Lab"