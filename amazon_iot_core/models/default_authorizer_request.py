from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DefaultAuthorizerRequest(SdkBaseModel):
    authorizer_name: str = Field(alias="authorizerName")
    """The authorizer name."""


class DefaultAuthorizerRequestDict(TypedDict):
    authorizer_name: str
