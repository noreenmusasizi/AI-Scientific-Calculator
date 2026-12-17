import pytest

from app.engine.memory.functions import CalculatorMemory


@pytest.fixture
def memory():
    return CalculatorMemory()


def test_initial_memory_is_zero(memory):
    assert all(value == 0 for value in memory.get_all().values())


def test_store_and_recall(memory):
    memory.store("A", 25)
    assert memory.recall("A") == 25


def test_register_names_are_case_insensitive(memory):
    memory.store("a", 50)
    assert memory.recall("A") == 50


def test_memory_add(memory):
    memory.store("M", 10)
    assert memory.add(5) == 15


def test_memory_subtract(memory):
    memory.store("M", 20)
    assert memory.subtract(5) == 15


def test_clear_single_register(memory):
    memory.store("B", 100)
    memory.clear("B")
    assert memory.recall("B") == 0


def test_clear_all_registers(memory):
    memory.store("A", 10)
    memory.store("B", 20)

    memory.clear_all()

    assert all(value == 0 for value in memory.get_all().values())


def test_invalid_register_raises_error(memory):
    with pytest.raises(ValueError):
        memory.store("Z", 10)


def test_get_all_returns_copy(memory):
    values = memory.get_all()
    values["A"] = 100

    assert memory.recall("A") == 0


def test_memory_instances_are_independent():
    first = CalculatorMemory()
    second = CalculatorMemory()

    first.store("A", 100)

    assert second.recall("A") == 0

from app.engine.calculator import CalculatorEngine


def test_calculator_engine_memory_integration():
    calc = CalculatorEngine()

    calc.store_memory("A", 250)

    assert calc.recall_memory("A") == 250


def test_calculator_engine_memory_addition():
    calc = CalculatorEngine()

    calc.store_memory("M", 100)

    assert calc.add_memory(50) == 150


def test_calculator_engine_memory_subtraction():
    calc = CalculatorEngine()

    calc.store_memory("M", 100)

    assert calc.subtract_memory(30) == 70


def test_calculator_engine_clear_all_memory():
    calc = CalculatorEngine()

    calc.store_memory("A", 100)
    calc.store_memory("B", 200)

    calc.clear_all_memory()

    assert calc.recall_memory("A") == 0
    assert calc.recall_memory("B") == 0

def test_ans_previous_calculation():
    calc = CalculatorEngine()

    calc.history.add_calculation("25 * 4", 100)

    assert calc.evaluate("Ans + 50") == 150


def test_ans_multiple_calculations():
    calc = CalculatorEngine()

    calc.history.add_calculation("25 * 4", 100)

    assert calc.evaluate("Ans + 50") == 150

    calc.history.add_calculation("Ans + 50", 150)

    assert calc.evaluate("Ans / 3") == 50


def test_ans_unavailable_initially():
    calc = CalculatorEngine()

    with pytest.raises(ValueError):
        calc.evaluate("Ans + 10")

def test_variable_assignment():
    calc = CalculatorEngine()

    assert calc.submit_expression("A = 25") == 25
    assert calc.recall_memory("A") == 25


def test_multiple_variable_assignments():
    calc = CalculatorEngine()

    calc.submit_expression("A = 25")
    calc.submit_expression("B = 5")

    assert calc.evaluate("A + B") == 30
    assert calc.evaluate("A * B") == 125


def test_variable_assignment_with_powers():
    calc = CalculatorEngine()

    calc.submit_expression("A = 25")
    calc.submit_expression("B = 5")

    assert calc.evaluate("A^2 + B^2") == 650


def test_lowercase_variable_assignment():
    calc = CalculatorEngine()

    assert calc.submit_expression("a = 40") == 40
    assert calc.evaluate("A + 10") == 50


def test_variable_assignment():
    calc = CalculatorEngine()

    assert calc.submit_expression("A = 25") == 25
    assert calc.recall_memory("A") == 25


def test_multiple_variable_assignments():
    calc = CalculatorEngine()

    calc.submit_expression("A = 25")
    calc.submit_expression("B = 5")

    assert calc.evaluate("A + B") == 30
    assert calc.evaluate("A * B") == 125


def test_variable_assignment_with_powers():
    calc = CalculatorEngine()

    calc.submit_expression("A = 25")
    calc.submit_expression("B = 5")

    assert calc.evaluate("A^2 + B^2") == 650


def test_lowercase_variable_assignment():
    calc = CalculatorEngine()

    assert calc.submit_expression("a = 40") == 40
    assert calc.evaluate("A + 10") == 50
