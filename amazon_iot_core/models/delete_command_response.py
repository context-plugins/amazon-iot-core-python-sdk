from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeleteCommandResponse(SdkBaseModel):
    status_code: Optional[int] = Field(default=UNSET, alias="statusCode")
    """The status code for the command deletion request. The status code is in the 200 range for a successful request.
    If the command hasn't been deprecated, or has been deprecated for a duration that is shorter than the maximum time
    out duration of 12 hours, when calling the DeleteCommand request, the deletion will be scheduled and a 202 status
    code will be returned. While the command is being deleted, it will be in a pendingDeletion state. Once the time out
    duration has been reached, the command will be permanently removed from your account. If the command has been
    deprecated for a duration that is"""


class DeleteCommandResponseDict(TypedDict):
    status_code: NotRequired[int]
