from .models import AssessmentInput

MAX_OBSERVATIONS = 100
MAX_TEXT = 4000

class InputError(ValueError):
    pass

def validate_input(item: AssessmentInput) -> AssessmentInput:
    if not item.project.strip():
        raise InputError("Project name must not be empty.")
    if len(item.project) > 200:
        raise InputError("Project name is too long.")
    if not item.scope or not all(isinstance(x, str) and x.strip() for x in item.scope):
        raise InputError("At least one non-empty scope item is required.")
    if len(item.observations) > MAX_OBSERVATIONS:
        raise InputError(f"At most {MAX_OBSERVATIONS} observations are supported.")
    for i, obs in enumerate(item.observations, 1):
        if not obs.asset.strip() or not obs.category.strip() or not obs.description.strip():
            raise InputError(f"Observation {i} requires asset, category, and description.")
        if any(len(value) > MAX_TEXT for value in (obs.asset, obs.category, obs.description, obs.evidence, obs.source)):
            raise InputError(f"Observation {i} contains a field that is too long.")
    return item
