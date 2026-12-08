from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.confidence_level import ConfidenceLevelOrStr


class ViolationEventAdditionalInfo(SdkBaseModel):
    confidence_level: Optional[ConfidenceLevelOrStr] = Field(default=UNSET, alias="confidenceLevel")
    """The sensitivity of anomalous behavior evaluation. Can be Low, Medium, or High."""


class ViolationEventAdditionalInfoDict(TypedDict):
    confidence_level: NotRequired[ConfidenceLevelOrStr]
