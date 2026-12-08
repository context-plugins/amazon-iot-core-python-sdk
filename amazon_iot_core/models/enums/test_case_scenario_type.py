from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TestCaseScenarioType(str, Enum):
    """Provides test case scenario type. Type is one of the following: Advanced Basic"""

    ADVANCED = "Advanced"
    BASIC = "Basic"

    __str__ = str.__str__


TestCaseScenarioTypeOrStr: TypeAlias = Annotated[TestCaseScenarioType | str, open_enum_validator(TestCaseScenarioType)]
