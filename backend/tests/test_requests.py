"""اختبارات مسارات /requests"""


def test_create_service_request(client, sample_customer):
    payload = {
        "customer_id": sample_customer.id,
        "specialty": "plumbing",
        "description": "تسريب في المطبخ",
        "address": "الرياض، حي النرجس",
    }
    res = client.post("/requests/", json=payload)
    assert res.status_code == 200
    data = res.json()
    assert data["specialty"] == "plumbing"
    assert data["status"] == "pending"


def test_get_request_not_found(client):
    res = client.get("/requests/non-existent-id")
    assert res.status_code == 404


def test_submit_offer_updates_costs(client, sample_customer, sample_technician):
    create_res = client.post("/requests/", json={
        "customer_id": sample_customer.id,
        "specialty": "electrical",
        "address": "جدة",
    })
    request_id = create_res.json()["id"]

    offer_res = client.post(
        f"/requests/offer?technician_id={sample_technician.id}",
        json={
            "request_id": request_id,
            "materials_cost": 150,
            "labor_cost": 100,
            "extra_fees": 10,
        },
    )
    assert offer_res.status_code == 200
    data = offer_res.json()
    assert data["materials_cost"] == 150
    assert data["labor_cost"] == 100
    assert data["status"] == "offer_sent"
