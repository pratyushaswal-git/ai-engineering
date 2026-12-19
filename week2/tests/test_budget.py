"""Day 5: write YOUR tests here. Read Day 5 in GUIDE.md first."""
import pytest
from budget import budget_status, remaining


def test_ok():
    assert budget_status(50, 100) == "ok"


# Your tests go below. Aim for the edges: exactly 80%, exactly 100%, zero, negative.
