from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EffectivePoliciesRequest(SdkBaseModel):
    principal: Optional[str] = UNSET
    """The principal. Valid principals are CertificateArn (arn:aws:iot:region:accountId:cert/certificateId),
    thingGroupArn (arn:aws:iot:region:accountId:thinggroup/groupName) and CognitoId (region:id)."""

    cognito_identity_pool_id: Optional[str] = Field(default=UNSET, alias="cognitoIdentityPoolId")
    """The Cognito identity pool ID."""


class EffectivePoliciesRequestDict(TypedDict):
    principal: NotRequired[str]
    cognito_identity_pool_id: NotRequired[str]
