import pytest

from calculator.operations import Operations
from calculator.factory import CalculationFactory
from calculator.session import CalculatorSession
from calculator.commands import LastCommand

def test_adjust_order():
    result = Operations.adjust(5, offset=3, scale=2)
    assert result == 16

def test_adjust_default_scale():
    result = Operations.adjust(12, offset=-4)
    assert result == 8

def test_span_negative_numbers():
    result = Operations.span(-20, -5, -10, -5)
    assert result == 15

def test_span_empty():
    with pytest.raises(ValueError):
        Operations.span()

def test_invalid_adjust_option():
    with pytest.raises(ValueError):
        CalculationFactory.create("adjust", 10, discount=5)

def test_failed_calculation_preserves_history():
    session = CalculatorSession()

    first = CalculationFactory.create("add", 10, 5)
    session.calculate(first)

    failed = CalculationFactory.create("span", 7)

    with pytest.raises(ValueError):
        session.calculate(failed)

    assert session.get_history() == [(first, 15.0)]
    assert LastCommand(session).execute() == "add 10.0 5.0 = 15.0000"