from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class JobProcessDetails(SdkBaseModel):
    processing_targets: Optional[list[str]] = Field(default=UNSET, alias="processingTargets")
    """The target devices to which the job execution is being rolled out. This value will be null after the job
    execution has finished rolling out to all the target devices."""

    number_of_canceled_things: Optional[int] = Field(default=UNSET, alias="numberOfCanceledThings")
    """The number of things that cancelled the job."""

    number_of_succeeded_things: Optional[int] = Field(default=UNSET, alias="numberOfSucceededThings")
    """The number of things which successfully completed the job."""

    number_of_failed_things: Optional[int] = Field(default=UNSET, alias="numberOfFailedThings")
    """The number of things that failed executing the job."""

    number_of_rejected_things: Optional[int] = Field(default=UNSET, alias="numberOfRejectedThings")
    """The number of things that rejected the job."""

    number_of_queued_things: Optional[int] = Field(default=UNSET, alias="numberOfQueuedThings")
    """The number of things that are awaiting execution of the job."""

    number_of_in_progress_things: Optional[int] = Field(default=UNSET, alias="numberOfInProgressThings")
    """The number of things currently executing the job."""

    number_of_removed_things: Optional[int] = Field(default=UNSET, alias="numberOfRemovedThings")
    """The number of things that are no longer scheduled to execute the job because they have been deleted or have been
    removed from the group that was a target of the job."""

    number_of_timed_out_things: Optional[int] = Field(default=UNSET, alias="numberOfTimedOutThings")
    """The number of things whose job execution status is TIMED_OUT."""


class JobProcessDetailsDict(TypedDict):
    processing_targets: NotRequired[list[str]]
    number_of_canceled_things: NotRequired[int]
    number_of_succeeded_things: NotRequired[int]
    number_of_failed_things: NotRequired[int]
    number_of_rejected_things: NotRequired[int]
    number_of_queued_things: NotRequired[int]
    number_of_in_progress_things: NotRequired[int]
    number_of_removed_things: NotRequired[int]
    number_of_timed_out_things: NotRequired[int]
