from app import app
from parking import fee


def test_a_short_stop_is_free():
    assert fee(15) == 0


def test_a_started_hour_is_paid():
    assert fee(135) == 18


def test_a_day_has_its_price():
    assert fee(20 * 60) == 48


def test_the_service_answers_with_the_fee():
    assert app.test_client().get("/fee?minutes=61").json == {"fee": 12}
