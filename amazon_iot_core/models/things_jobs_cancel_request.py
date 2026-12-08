from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ThingsJobsCancelRequest(SdkBaseModel):
    expected_version: Optional[int] = Field(default=UNSET, alias="expectedVersion")
    """(Optional) The expected current version of the job execution. Each time you update the job execution, its version
    is incremented. If the version of the job execution stored in Jobs does not match, the update is rejected with a
    VersionMismatch error, and an ErrorResponse that contains the current job execution status data is returned. (This
    makes it unnecessary to perform a separate DescribeJobExecution request in order to obtain the job execution status
    data.)"""

    status_details: Optional[dict[str, str]] = Field(default=UNSET, alias="statusDetails")
    """A collection of name/value pairs that describe the status of the job execution. If not specified, the
    statusDetails are unchanged. You can specify at most 10 name/value pairs."""


class ThingsJobsCancelRequestDict(TypedDict):
    expected_version: NotRequired[int]
    status_details: NotRequired[dict[str, str]]
