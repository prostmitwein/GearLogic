import pytest
import pygame
from project import shift_up, shift_down, update_physics

def test_shift_up_success():
    gear, msg = shift_up(1, 35)
    assert gear == 2
    assert "Shifted UP to gear 2" in msg

def test_shift_up_too_slow():
    gear, msg = shift_up(1, 20)
    assert gear == 1
    assert "Too slow" in msg

def test_shift_up_max_gear():
    gear, msg = shift_up(8, 500)
    assert gear == 8
    assert msg == ""

def test_shift_down_success():
    gear, msg = shift_down(2, 45)
    assert gear == 1
    assert "Shifted DOWN to gear 1" in msg

def test_shift_down_too_fast():
    gear, msg = shift_down(2, 60)
    assert gear == 2
    assert "Too fast" in msg

def test_shift_down_min_gear():
    gear, msg = shift_down(0, 0)
    assert gear == 0
    assert msg == ""

class MockKeys:
    def __init__(self, w=False, s=False):
        self.w = w
        self.s = s

    def __getitem__(self, key):
        if key == pygame.K_w:
            return self.w
        if key == pygame.K_s:
            return self.s
        return False

def test_update_physics_accelerate():
    keys = MockKeys(w=True)
    dt = 1.0
    speed, msg, cap = update_physics(dt, keys, 10, 1, "")
    assert cap == 40
    assert speed == 40
    assert msg == "Accelerating"

    speed2, msg2, cap2 = update_physics(0.1, keys, 10, 1, "")
    assert cap2 == 40
    assert speed2 == 16.0
    assert msg2 == "Accelerating"

def test_update_physics_at_cap():
    keys = MockKeys(w=True)
    dt = 1.0
    speed, msg, cap = update_physics(dt, keys, 40, 1, "")
    assert speed == 40
    assert msg == "At gear cap"

def test_update_physics_brake():
    keys = MockKeys(s=True)
    dt = 0.5
    speed, msg, cap = update_physics(dt, keys, 100, 1, "")
    assert cap == 40
    assert speed == 60
    assert msg == "Braking"

def test_update_physics_brake_to_zero():
    keys = MockKeys(s=True)
    dt = 2.0
    speed, msg, cap = update_physics(dt, keys, 10, 1, "")
    assert speed == 0
    assert msg == "Braking"

def test_update_physics_coast():
    keys = MockKeys()
    dt = 1.0
    speed, msg, cap = update_physics(dt, keys, 50, 1, "Status Message Unchanged")
    assert speed == 40
    assert msg == "Status Message Unchanged"

def test_update_physics_coast_to_zero():
    keys = MockKeys()
    dt = 5.0
    speed, msg, cap = update_physics(dt, keys, 10, 1, "")
    assert speed == 0
