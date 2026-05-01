from src.backtests import basel_traffic_light

def test_traffic_light():
    assert basel_traffic_light(0) == "GREEN"
    assert basel_traffic_light(5) == "YELLOW"
    assert basel_traffic_light(10) == "RED"
