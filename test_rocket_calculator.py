"""
Student Name: Andrianarivo Andy

test file for the main project program: `rocket_calculator.py`
"""

import pytest
from pytest import approx

from rocket_calculator import calculate_delta_v, calculate_exhaust_velocity, calculate_required_fuel, get_gravity_acceleration

def test_calculate_exhaust_velocity():
    assert calculate_exhaust_velocity(200) == approx(1961.33, rel= 1e-6)
    assert calculate_exhaust_velocity(250) == approx(2451.6625, rel= 1e-6)
    assert calculate_exhaust_velocity(260) == approx(2549.729, rel= 1e-6)
    assert calculate_exhaust_velocity(300) == approx(2941.995, rel= 1e-6)
    assert calculate_exhaust_velocity(311) == approx(3049.86815, rel= 1e-6)
    assert calculate_exhaust_velocity(350) == approx(3432.3275, rel= 1e-6)
    assert calculate_exhaust_velocity(400) == approx(3922.66, rel= 1e-6)
    assert calculate_exhaust_velocity(1000) == approx(9806.65, rel= 1e-6)
    assert calculate_exhaust_velocity(3000) == approx(29419.95, rel= 1e-6)
    assert calculate_exhaust_velocity(450) == approx(4412.9925, rel= 1e-6)

def test_calculate_delta_v():
    assert calculate_delta_v(5000.0, 90000.0, 300.0) == approx(8662.52475451, rel= 1e-6)
    assert calculate_delta_v(15000.0, 90000.0, 300.0) == approx(5724.85800455, rel= 1e-6)
    assert calculate_delta_v(10000.0, 40000.0, 300.0) == approx(4734.9575387, rel= 1e-6)
    assert calculate_delta_v(10000.0, 150000.0, 300.0) == approx(8156.94132896, rel= 1e-6)
    assert calculate_delta_v(10000.0, 200000.0, 300.0) == approx(8956.97103526, rel= 1e-6)
    assert calculate_delta_v(10000.0, 90000.0, 250.0) == approx(5645.16155986, rel= 1e-6)
    assert calculate_delta_v(10000.0, 90000.0, 311.0) == approx(7022.58085449, rel= 1e-6)
    assert calculate_delta_v(10000.0, 90000.0, 450.0) == approx(10161.2908078, rel= 1e-6)
    assert calculate_delta_v(2000.0, 18000.0, 350.0) == approx(7903.22462578, rel= 1e-6)

def test_calculate_required_fuel():
    assert calculate_required_fuel(2000.0, 10000.0, 300.0) == pytest.approx(9735.043269650, rel=1e-6)
    assert calculate_required_fuel(8000.0, 10000.0, 300.0) == pytest.approx(141688.3864817896, rel=1e-6)
    assert calculate_required_fuel(10000.0, 10000.0, 300.0) == pytest.approx(289357.68707215745, rel=1e-6)
    assert calculate_required_fuel(5000.0, 2000.0, 300.0) == pytest.approx(8942.717890399212, rel=1e-6)
    assert calculate_required_fuel(5000.0, 5000.0, 300.0) == pytest.approx(22356.794725998032, rel=1e-6)
    assert calculate_required_fuel(5000.0, 15000.0, 300.0) == pytest.approx(67070.38417799408, rel=1e-6)
    assert calculate_required_fuel(5000.0, 10000.0, 250.0) == pytest.approx(66862.454472073, rel=1e-6)
    assert calculate_required_fuel(5000.0, 10000.0, 350.0) == pytest.approx(32919.33999603082, rel=1e-6)
    assert calculate_required_fuel(5000.0, 10000.0, 450.0) == pytest.approx(21050.133485307484, rel=1e-6)
    assert calculate_required_fuel(3000.0, 1000.0, 320.0) == pytest.approx(1601.2288023469089, rel=1e-6)

def test_get_gravity_acceleration():
    # 1% of margin for each test because earth radius is not constant everywhere and has a big margin of error
    assert get_gravity_acceleration(0) == approx(9.80665, rel=1e-2)
    assert get_gravity_acceleration(100) == approx(9.806342154, rel=1e-2)
    assert get_gravity_acceleration(1000) == approx(9.803572201, rel=1e-2)
    assert get_gravity_acceleration(8849) == approx(9.77946479, rel=1e-2)
    assert get_gravity_acceleration(10000) == approx(9.77593709, rel=1e-2)
    assert get_gravity_acceleration(100000) == approx(9.505897017, rel=1e-2)
    assert get_gravity_acceleration(1e6) == approx(7.326275226701, rel=1e-2)
    assert get_gravity_acceleration(400000) == approx(8.682210890, rel=1e-2)
    assert get_gravity_acceleration(35786000) == approx(0.2239739615, rel=1e-2)

pytest.main(["-v", "--tb=line", "-rN", __file__])