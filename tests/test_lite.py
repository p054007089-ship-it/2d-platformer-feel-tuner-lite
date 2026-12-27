#!/usr/bin/env python3
"""Tests for the free MIT Lite scripts (pure Python 3.9+ stdlib).

Verifies the design-intent formulas, the forgiveness-timer logic (via a tiny reference model that mirrors the
scripts line by line) and the structure of coyote_buffer_jump.gd / CoyoteBufferJump.cs.
Honest scope: the scripts are written to Godot 4.x / Unity 2D specifications and are not executed inside an editor here.

Run from the repo root:   python3 -m unittest discover -s tests -v
"""

from __future__ import annotations

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
GD = (ROOT / "coyote_buffer_jump.gd").read_text(encoding="utf-8")
CS = (ROOT / "CoyoteBufferJump.cs").read_text(encoding="utf-8")


def derive(height: float, t_apex: float) -> tuple[float, float]:
    return 2.0 * height / (t_apex * t_apex), 2.0 * height / t_apex


class Model:
    """Line-by-line model of the timers used in both scripts (up is negative like Godot)."""

    def __init__(self, coyote=0.10, buffer=0.12, cut=0.5, height=96.0, t_apex=0.40) -> None:
        self.coyote_time, self.jump_buffer, self.cut = coyote, buffer, cut
        self.g, v = derive(height, t_apex)
        self.jump_velocity = -v
        self.vy, self._coyote, self._buffer = 0.0, 0.0, 0.0

    def tick(self, delta: float, on_floor: bool, pressed: bool, released: bool) -> None:
        if on_floor:
            self._coyote = self.coyote_time
        else:
            self._coyote = max(self._coyote - delta, 0.0)
            self.vy += self.g * delta
        self._buffer = self.jump_buffer if pressed else max(self._buffer - delta, 0.0)
        if self._buffer > 0.0 and self._coyote > 0.0:
            self.vy, self._buffer, self._coyote = self.jump_velocity, 0.0, 0.0
        if released and self.vy < 0.0:
            self.vy *= self.cut


class TestFormulas(unittest.TestCase):
    def test_gravity_and_velocity_hit_design_height(self) -> None:
        g, v = derive(96.0, 0.40)
        self.assertAlmostEqual(g, 1200.0, places=6)
        self.assertAlmostEqual(v, 480.0, places=6)
        self.assertAlmostEqual(v * v / (2 * g), 96.0, places=6)  # v^2 / 2g == height
        self.assertAlmostEqual(v / g, 0.40, places=9)  # v / g == time to apex


class TestForgivenessTimers(unittest.TestCase):
    def test_coyote_allows_late_jump_but_not_too_late(self) -> None:
        m = Model()
        m.tick(1 / 60, True, False, False)  # grounded
        for _ in range(3):  # 50 ms after walking off the ledge
            m.tick(1 / 60, False, False, False)
        m.tick(1 / 60, False, True, False)  # jump pressed within the 100 ms window
        self.assertAlmostEqual(m.vy, m.jump_velocity)
        late = Model()
        late.tick(1 / 60, True, False, False)
        for _ in range(10):  # 166 ms in the air
            late.tick(1 / 60, False, False, False)
        late.tick(1 / 60, False, True, False)
        self.assertGreater(late.vy, late.jump_velocity)  # no jump fired

    def test_buffer_remembers_early_press_until_landing(self) -> None:
        m = Model()
        m.tick(1 / 60, False, True, False)  # pressed in the air, no coyote left
        self.assertGreater(m.vy, m.jump_velocity)
        m.tick(1 / 60, True, False, False)  # lands within the 120 ms buffer
        self.assertAlmostEqual(m.vy, m.jump_velocity)

    def test_variable_jump_cut_shortens_rising_jump(self) -> None:
        m = Model()
        m.tick(1 / 60, True, True, False)
        full = m.vy
        m.tick(1 / 60, False, False, True)
        self.assertLess(abs(m.vy), abs(full) * 0.75)


class TestScriptStructure(unittest.TestCase):
    def test_gdscript_module(self) -> None:
        for token in ["extends CharacterBody2D", "@export var jump_height", "@export var time_to_apex", "gravity = 2.0 * jump_height",
                      "jump_velocity = -2.0 * jump_height", "is_action_just_released(\"jump\")", "move_and_slide()", "_coyote", "_buffer"]:
            self.assertIn(token, GD)
        self.assertNotIn("    ", GD.replace("    #", ""))
        self.assertNotIn("uid://", GD)
        for line in GD.splitlines():
            if line.strip().startswith("func "):
                self.assertTrue(line.rstrip().endswith(":"))

    def test_unity_module(self) -> None:
        for token in ["class CoyoteBufferJump : MonoBehaviour", "RequireComponent(typeof(Rigidbody2D))", "2f * jumpHeight / (timeToApex * timeToApex)",
                      "GetButtonDown(\"Jump\")", "GetButtonUp(\"Jump\")", "OverlapCircle", "UNITY_6000_0_OR_NEWER"]:
            self.assertIn(token, CS)
        self.assertEqual(CS.count("{"), CS.count("}"))
        self.assertEqual(len(re.findall(r"\(", CS)), len(re.findall(r"\)", CS)))


if __name__ == "__main__":
    unittest.main()
