from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .key_pair import KeyPair, KeyPairDict


class CreateProvisioningClaimResponse(SdkBaseModel):
    certificate_id: Optional[str] = Field(default=UNSET, alias="certificateId")
    """The ID of the certificate."""

    certificate_pem: Optional[str] = Field(default=UNSET, alias="certificatePem")
    """The provisioning claim certificate."""

    key_pair: Optional[KeyPair] = Field(default=UNSET, alias="keyPair")
    expiration: Optional[RFC3339DateTime] = UNSET
    """The provisioning claim expiration time."""


class CreateProvisioningClaimResponseDict(TypedDict):
    certificate_id: NotRequired[str]
    certificate_pem: NotRequired[str]
    key_pair: NotRequired[KeyPairDict]
    expiration: NotRequired[RFC3339DateTime]
