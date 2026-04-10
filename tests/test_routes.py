def test_public_pages(client):
    """Ensure public pages are accessible without login."""
    assert client.get('/').status_code == 200
    assert client.get('/about').status_code == 200
    assert client.get('/contact').status_code == 200

def test_protected_dashboard(client):
    """Ensure dashboard is protected by login_required."""
    response = client.get('/patient/dashboard')
    assert response.status_code == 302 # Redirect to login