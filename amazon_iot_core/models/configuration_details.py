from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.configuration_status import ConfigurationStatusOrStr


class ConfigurationDetails(SdkBaseModel):
    configuration_status: Optional[ConfigurationStatusOrStr] = Field(default=UNSET, alias="configurationStatus")
    """The health status of KMS key and KMS access role. If either KMS key or KMS access role is UNHEALTHY, the return
    value will be UNHEALTHY. To use a customer managed KMS key, the value of configurationStatus must be HEALTHY."""

    error_code: Optional[str] = Field(default=UNSET, alias="errorCode")
    """The error code that indicates either the KMS key or the KMS access role is UNHEALTHY. Valid values:
    KMS_KEY_VALIDATION_ERROR and ROLE_VALIDATION_ERROR."""

    error_message: Optional[str] = Field(default=UNSET, alias="errorMessage")
    """The detailed error message that corresponds to the errorCode."""


class ConfigurationDetailsDict(TypedDict):
    configuration_status: NotRequired[ConfigurationStatusOrStr]
    error_code: NotRequired[str]
    error_message: NotRequired[str]
