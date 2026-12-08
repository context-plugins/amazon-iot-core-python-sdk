from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.canned_acl import CannedAclOrStr


class S3Action(SdkBaseModel):
    role_arn: str = Field(alias="roleArn")
    """The ARN of the IAM role that grants access."""

    bucket_name: str = Field(alias="bucketName")
    """The Amazon S3 bucket."""

    key: str
    """The object key. For more information, see Actions, resources, and condition keys for Amazon S3."""

    canned_acl: Optional[CannedAclOrStr] = Field(default=UNSET, alias="cannedAcl")
    """The Amazon S3 canned ACL that controls access to the object identified by the object key. For more information,
    see S3 canned ACLs."""


class S3ActionDict(TypedDict):
    role_arn: str
    bucket_name: str
    key: str
    canned_acl: NotRequired[CannedAclOrStr]
