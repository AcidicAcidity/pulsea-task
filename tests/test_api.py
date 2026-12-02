def test_duplicate_phone_returns_409(client):

    """1. Повторная регистрация с тем же телефоном возвращает 409"""

    client_data = {"name": "Иван", "phone": "+79991112233"}

    response1 = client.post("/clients/", json=client_data)
    assert response1.status_code == 201

    response2 = client.post("/clients/", json=client_data)
    assert response2.status_code == 409
    assert response2.json()["detail"] == "Клиент с таким номером телефона уже существует."

def test_visit_deducts_session_and_fails_when_empty(client):

    """2. Посещение списывает занятие, а когда занятия закончились, следующее посещение возвращает 400"""

    res = client.post("/clients/", json={"name": "Петр", "phone": "+79992223344"})
    client_id = res.json()["id"]

    client.post(f"/clients/{client_id}/memberships", json={"plan_id": 1})

    visit_res1 = client.post(f"/clients/{client_id}/visits")
    assert visit_res1.status_code == 201
    assert visit_res1.json()["visits_left"] == 0

    visit_res2 = client.post(f"/clients/{client_id}/visits")
    assert visit_res2.status_code == 400
    assert visit_res2.json()["detail"] == "Нет активного абонемента"

def test_unlimited_membership_does_not_deduct(client):

    """3. У безлимита занятия не списываются"""

    res = client.post("/clients/", json={"name": "Анна", "phone": "+79993334455"})
    client_id = res.json()["id"]

    client.post(f"/clients/{client_id}/memberships", json={"plan_id": 3})

    for _ in range(3):
        visit_res = client.post(f"/clients/{client_id}/visits")
        assert visit_res.status_code == 201
        assert visit_res.json()["visits_left"] is None

    history_res = client.get(f"/clients/{client_id}/visits")
    assert history_res.status_code == 200
    assert len(history_res.json()) == 3

def test_second_active_membership_returns_409(client):

    """4. Второй активный абонемент купить нельзя: 409"""

    res = client.post("/clients/", json={"name": "Мария", "phone": "+79994445566"})
    client_id = res.json()["id"]

    res1 = client.post(f"/clients/{client_id}/memberships", json={"plan_id": 2})
    assert res1.status_code == 201

    res2 = client.post(f"/clients/{client_id}/memberships", json={"plan_id": 1})
    assert res2.status_code == 409
    assert res2.json()["detail"] == "У клиента уже есть активный абонемент"
