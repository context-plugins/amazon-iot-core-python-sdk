from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.encryption_type import EncryptionTypeOrStr


class EncryptionConfigurationRequest(SdkBaseModel):
    encryption_type: EncryptionTypeOrStr = Field(alias="encryptionType")
    """The type of the KMS key."""

    kms_key_arn: Optional[str] = Field(default=UNSET, alias="kmsKeyArn")
    """The ARN of the customer managedKMS key."""

    kms_access_role_arn: Optional[str] = Field(default=UNSET, alias="kmsAccessRoleArn")
    """The Amazon Resource Name (ARN) of the IAM role assumed by Amazon Web Services IoT Core to call KMS on behalf of
    the customer."""


class EncryptionConfigurationRequestDict(TypedDict):
    encryption_type: EncryptionTypeOrStr
    kms_key_arn: NotRequired[str]
    kms_access_role_arn: NotRequired[str]
