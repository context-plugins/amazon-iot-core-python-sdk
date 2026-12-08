from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .configuration_details import ConfigurationDetails, ConfigurationDetailsDict
from .enums.encryption_type import EncryptionTypeOrStr


class DescribeEncryptionConfigurationResponse(SdkBaseModel):
    encryption_type: Optional[EncryptionTypeOrStr] = Field(default=UNSET, alias="encryptionType")
    """The type of the KMS key."""

    kms_key_arn: Optional[str] = Field(default=UNSET, alias="kmsKeyArn")
    """The ARN of the customer managed KMS key."""

    kms_access_role_arn: Optional[str] = Field(default=UNSET, alias="kmsAccessRoleArn")
    """The Amazon Resource Name (ARN) of the IAM role assumed by Amazon Web Services IoT Core to call KMS on behalf of
    the customer."""

    configuration_details: Optional[ConfigurationDetails] = Field(default=UNSET, alias="configurationDetails")
    last_modified_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastModifiedDate")
    """The date when encryption configuration is last updated."""


class DescribeEncryptionConfigurationResponseDict(TypedDict):
    encryption_type: NotRequired[EncryptionTypeOrStr]
    kms_key_arn: NotRequired[str]
    kms_access_role_arn: NotRequired[str]
    configuration_details: NotRequired[ConfigurationDetailsDict]
    last_modified_date: NotRequired[RFC3339DateTime]
