import pytest

from agentseclab.models import AssessmentInput
from agentseclab.validation import InputError, validate_input


def test_rejects_string_instead_of_scope_list():
    with pytest.raises(InputError):
        validate_input(AssessmentInput("Demo", "asset-a", ()))


def test_rejects_blank_scope_item():
    with pytest.raises(InputError):
        validate_input(AssessmentInput("Demo", ["Asset A", " "], ()))


def test_rejects_non_text_observation_fields():
    from agentseclab.models import Observation
    item = AssessmentInput("Demo", ["Asset A"], (Observation("Asset A", "web", "issue", evidence=123),))
    with pytest.raises(InputError):
        validate_input(item)
