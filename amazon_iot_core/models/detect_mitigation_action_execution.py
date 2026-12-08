from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_aws_io_t_detect_api import StatusAwsIoTDetectApiOrStr


class DetectMitigationActionExecution(SdkBaseModel):
    task_id: Optional[str] = Field(default=UNSET, alias="taskId")
    """The unique identifier of the task."""

    violation_id: Optional[str] = Field(default=UNSET, alias="violationId")
    """The unique identifier of the violation."""

    action_name: Optional[str] = Field(default=UNSET, alias="actionName")
    """The friendly name that uniquely identifies the mitigation action."""

    thing_name: Optional[str] = Field(default=UNSET, alias="thingName")
    """The name of the thing."""

    execution_start_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="executionStartDate")
    """The date a mitigation action was started."""

    execution_end_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="executionEndDate")
    """The date a mitigation action ended."""

    status: Optional[StatusAwsIoTDetectApiOrStr] = UNSET
    """The status of a mitigation action."""

    error_code: Optional[str] = Field(default=UNSET, alias="errorCode")
    """The error code of a mitigation action."""

    message: Optional[str] = UNSET
    """The message of a mitigation action."""


class DetectMitigationActionExecutionDict(TypedDict):
    task_id: NotRequired[str]
    violation_id: NotRequired[str]
    action_name: NotRequired[str]
    thing_name: NotRequired[str]
    execution_start_date: NotRequired[RFC3339DateTime]
    execution_end_date: NotRequired[RFC3339DateTime]
    status: NotRequired[StatusAwsIoTDetectApiOrStr]
    error_code: NotRequired[str]
    message: NotRequired[str]
