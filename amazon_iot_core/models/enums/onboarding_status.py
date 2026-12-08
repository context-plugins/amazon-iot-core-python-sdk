from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OnboardingStatus(str, Enum):
    """The onboarding status of the Sidewalk device in the import task."""

    INITIALIZED = "INITIALIZED"
    PENDING = "PENDING"
    ONBOARDED = "ONBOARDED"
    FAILED = "FAILED"

    __str__ = str.__str__


OnboardingStatusOrStr: TypeAlias = Annotated[OnboardingStatus | str, open_enum_validator(OnboardingStatus)]
