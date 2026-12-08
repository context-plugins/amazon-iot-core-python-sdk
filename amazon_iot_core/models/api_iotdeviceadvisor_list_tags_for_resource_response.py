from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ApiIotdeviceadvisorListTagsForResourceResponse(SdkBaseModel):
    tags: Optional[dict[str, str]] = UNSET
    """The tags attached to the IoT Device Advisor resource."""


class ApiIotdeviceadvisorListTagsForResourceResponseDict(TypedDict):
    tags: NotRequired[dict[str, str]]
