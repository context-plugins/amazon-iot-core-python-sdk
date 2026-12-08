from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .wi_fi_cellular import WiFiCellular, WiFiCellularDict


class AdvancedConfiguration(SdkBaseModel):
    wi_fi_cellular: Optional[WiFiCellular] = Field(default=UNSET, alias="WiFiCellular")


class AdvancedConfigurationDict(TypedDict):
    wi_fi_cellular: NotRequired[WiFiCellularDict]
