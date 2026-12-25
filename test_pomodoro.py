"""Unit tests for the timer logic and text rendering (no terminal needed)."""

import unittest
from unittest import mock

import pomodoro
from pomodoro import PAUSE, WORK, Pomodoro


class Rendering(unittest.TestCase):
    def test_format_mmss(self):
        self.assertEqual(pomodoro.format_mmss(0), "00:00")
        self.assertEqual(pomodoro.format_mmss(65), "01:05")
        self.assertEqual(pomodoro.format_mmss(100 * 60), "100:00")

    def test_big_digits_have_equal_row_widths(self):
        for lines in (pomodoro.money_time_lines("12:34"), pomodoro.block_time_lines("56:78", 2)):
            self.assertEqual(len({len(line) for line in lines}), 1)

    def test_centered_fills_the_width(self):
        plain, styled = pomodoro.centered("abc", "<abc>", 10)
        self.assertEqual(len(plain), 10)
        self.assertEqual(plain.strip(), "abc")
        self.assertIn("<abc>", styled)


class Phases(unittest.TestCase):
    def run_timer(self, loops):
        timer, seen = Pomodoro(25, 5, loops), []
        with mock.patch.object(timer, "countdown", lambda phase, minutes, n: seen.append((phase, minutes, n))), \
             mock.patch.object(timer, "wait_for_enter", lambda phase, n: None), \
             mock.patch.object(pomodoro, "notify", lambda message: None):
            timer.run()
        return timer, seen

    def test_ends_after_last_work_phase_without_a_break(self):
        timer, seen = self.run_timer(2)
        self.assertEqual(seen, [(WORK, 25, 1), (PAUSE, 5, 1), (WORK, 25, 2)])
        self.assertEqual(timer.completed, 2)


if __name__ == "__main__":
    unittest.main()
