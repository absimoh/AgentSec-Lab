import pytest
from agentseclab.models import AssessmentInput
from agentseclab.validation import InputError, validate_input

def test_requires_scope():
    with pytest.raises(InputError):
        validate_input(AssessmentInput("Demo", [], ()))

def test_valid_input_is_accepted():
    item = AssessmentInput("Demo", ["Asset A"], ())
    assert validate_input(item) == item
