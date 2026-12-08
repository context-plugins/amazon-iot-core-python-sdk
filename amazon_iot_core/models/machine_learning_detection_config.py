from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.confidence_level import ConfidenceLevelOrStr


class MachineLearningDetectionConfig(SdkBaseModel):
    confidence_level: ConfidenceLevelOrStr = Field(alias="confidenceLevel")
    """The sensitivity of anomalous behavior evaluation. Can be Low, Medium, or High."""


class MachineLearningDetectionConfigDict(TypedDict):
    confidence_level: ConfidenceLevelOrStr
