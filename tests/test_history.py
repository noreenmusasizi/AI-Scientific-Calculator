import pytest

from app.engine.history import CalculatorHistory


def test_add_calculation():
    history = CalculatorHistory()

    history.add_calculation("10+5", 15)

    assert len(history.get_history()) == 1
    assert history.get_history()[0]["expression"] == "10+5"
    assert history.get_history()[0]["result"] == 15


def test_last_answer():
    history = CalculatorHistory()

    history.add_calculation("10+5", 15)

    assert history.get_last_answer() == 15


def test_multiple_calculations():
    history = CalculatorHistory()

    history.add_calculation("10+5", 15)
    history.add_calculation("20*2", 40)

    assert len(history.get_history()) == 2
    assert history.get_last_answer() == 40


def test_get_calculation():
    history = CalculatorHistory()

    history.add_calculation("5+5", 10)

    assert history.get_calculation(0)["result"] == 10


def test_invalid_history_index():
    history = CalculatorHistory()

    with pytest.raises(IndexError):
        history.get_calculation(0)


def test_clear_history():
    history = CalculatorHistory()

    history.add_calculation("5+5", 10)
    history.clear_history()

    assert history.get_history() == []
    assert history.get_last_answer() is None


def test_history_is_independent_copy():
    history = CalculatorHistory()

    history.add_calculation("2+3", 5)

    copied_history = history.get_history()
    copied_history.clear()

    assert len(history.get_history()) == 1

def test_get_previous_calculation():
    history = CalculatorHistory()

    history.add_calculation("2+3", 5)
    history.add_calculation("10*4", 40)

    assert history.get_previous()["result"] == 5


def test_get_next_calculation():
    history = CalculatorHistory()

    history.add_calculation("2+3", 5)
    history.add_calculation("10*4", 40)

    history.get_previous()

    assert history.get_next()["result"] == 40


def test_previous_at_beginning():
    history = CalculatorHistory()

    history.add_calculation("2+3", 5)

    with pytest.raises(IndexError):
        history.get_previous()


def test_next_at_end():
    history = CalculatorHistory()

    history.add_calculation("2+3", 5)

    with pytest.raises(IndexError):
        history.get_next()
