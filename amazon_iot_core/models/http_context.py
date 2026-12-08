from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class HttpContext(SdkBaseModel):
    headers: Optional[dict[str, str]] = UNSET
    """The header keys and values in an HTTP authorization request."""

    query_string: Optional[str] = Field(default=UNSET, alias="queryString")
    """The query string keys and values in an HTTP authorization request."""


class HttpContextDict(TypedDict):
    headers: NotRequired[dict[str, str]]
    query_string: NotRequired[str]
