from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class JobsTargetsRequest(SdkBaseModel):
    targets: list[str]
    """A list of thing group ARNs that define the targets of the job."""

    comment: Optional[str] = UNSET
    """An optional comment string describing why the job was associated with the targets."""


class JobsTargetsRequestDict(TypedDict):
    targets: list[str]
    comment: NotRequired[str]
