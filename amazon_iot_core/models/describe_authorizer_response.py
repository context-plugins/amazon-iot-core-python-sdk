from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .authorizer_description import AuthorizerDescription, AuthorizerDescriptionDict


class DescribeAuthorizerResponse(SdkBaseModel):
    authorizer_description: Optional[AuthorizerDescription] = Field(default=UNSET, alias="authorizerDescription")


class DescribeAuthorizerResponseDict(TypedDict):
    authorizer_description: NotRequired[AuthorizerDescriptionDict]
