from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.include_socket_information import IncludeSocketInformationOrStr


class ConnectivityFilter(SdkBaseModel):
    include_socket_information: Optional[list[IncludeSocketInformationOrStr]] = Field(
        default=UNSET, alias="includeSocketInformation"
    )
    """A list of fleet indexing APIs for which to enable socket information retrieval. Currently, the only supported
    value is GET_THING_CONNECTIVITY_DATA."""


class ConnectivityFilterDict(TypedDict):
    include_socket_information: NotRequired[list[IncludeSocketInformationOrStr]]
