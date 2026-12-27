from .models import AssessmentInput

MAX_OBSERVATIONS = 100
MAX_SCOPE_ITEMS = 100
MAX_TEXT = 4000


class InputError(ValueError):
    pass


def validate_input(item: AssessmentInput) -> AssessmentInput:
    if not isinstance(item.project, str) or not item.project.strip():
        raise InputError("Project name must not be empty.")
    if len(item.project) > 200:
        raise InputError("Project name is too long.")
    if not isinstance(item.scope, list) or not item.scope:
        raise InputError("Scope must be a list containing at least one item.")
    if len(item.scope) > MAX_SCOPE_ITEMS:
        raise InputError(f"At most {MAX_SCOPE_ITEMS} scope items are supported.")
    for index, scope_item in enumerate(item.scope, 1):
        if not isinstance(scope_item, str) or not scope_item.strip():
            raise InputError(f"Scope item {index} must be non-empty text.")
        if len(scope_item) > MAX_TEXT:
            raise InputError(f"Scope item {index} is too long.")
    if len(item.observations) > MAX_OBSERVATIONS:
        raise InputError(f"At most {MAX_OBSERVATIONS} observations are supported.")
    for i, obs in enumerate(item.observations, 1):
        fields = (obs.asset, obs.category, obs.description, obs.evidence, obs.source)
        if any(not isinstance(value, str) for value in fields):
            raise InputError(f"Observation {i} fields must be text.")
        if not obs.asset.strip() or not obs.category.strip() or not obs.description.strip():
            raise InputError(f"Observation {i} requires asset, category, and description.")
        if any(len(value) > MAX_TEXT for value in fields):
            raise InputError(f"Observation {i} contains a field that is too long.")
    return item
