
import pytest

from src.simulation.verlet import velocity_verlet


def test_valid_input():
    position, velocity = velocity_verlet(
        (10.0, 20.0),
        (2.0, 3.0),
        (1.0, 2.0),
        (1.5, 2.5),
        2.0
    )

    assert position == (16.0, 30.0)
    assert velocity == (4.5, 7.5)


def test_zero_dt():
    with pytest.raises(ValueError):
        velocity_verlet((0, 0), (1, 1), (1, 1), (1, 1), 0)


def test_negative_dt():
    with pytest.raises(ValueError):
        velocity_verlet((0, 0), (1, 1), (1, 1), (1, 1), -1)


def test_invalid_vector_length():
    with pytest.raises(ValueError):
        velocity_verlet((1,), (1, 1), (1, 1), (1, 1), 1)


def test_string_in_vector():
    with pytest.raises(TypeError):
        velocity_verlet(("hello", 2), (1, 1), (1, 1), (1, 1), 1)


def test_nan_in_vector():
    with pytest.raises(ValueError):
        velocity_verlet((float("nan"), 2), (1, 1), (1, 1), (1, 1), 1)
