from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_aws_io_t_thing_registration_tasks_api import StatusAwsIoTThingRegistrationTasksApiOrStr


class DescribeThingRegistrationTaskResponse(SdkBaseModel):
    task_id: Optional[str] = Field(default=UNSET, alias="taskId")
    """The task ID."""

    creation_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="creationDate")
    """The task creation date."""

    last_modified_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastModifiedDate")
    """The date when the task was last modified."""

    template_body: Optional[str] = Field(default=UNSET, alias="templateBody")
    """The task's template."""

    input_file_bucket: Optional[str] = Field(default=UNSET, alias="inputFileBucket")
    """The S3 bucket that contains the input file."""

    input_file_key: Optional[str] = Field(default=UNSET, alias="inputFileKey")
    """The input file key."""

    role_arn: Optional[str] = Field(default=UNSET, alias="roleArn")
    """The role ARN that grants access to the input file bucket."""

    status: Optional[StatusAwsIoTThingRegistrationTasksApiOrStr] = UNSET
    """The status of the bulk thing provisioning task."""

    message: Optional[str] = UNSET
    """The message."""

    success_count: Optional[int] = Field(default=UNSET, alias="successCount")
    """The number of things successfully provisioned."""

    failure_count: Optional[int] = Field(default=UNSET, alias="failureCount")
    """The number of things that failed to be provisioned."""

    percentage_progress: Optional[int] = Field(default=UNSET, alias="percentageProgress")
    """The progress of the bulk provisioning task expressed as a percentage."""


class DescribeThingRegistrationTaskResponseDict(TypedDict):
    task_id: NotRequired[str]
    creation_date: NotRequired[RFC3339DateTime]
    last_modified_date: NotRequired[RFC3339DateTime]
    template_body: NotRequired[str]
    input_file_bucket: NotRequired[str]
    input_file_key: NotRequired[str]
    role_arn: NotRequired[str]
    status: NotRequired[StatusAwsIoTThingRegistrationTasksApiOrStr]
    message: NotRequired[str]
    success_count: NotRequired[int]
    failure_count: NotRequired[int]
    percentage_progress: NotRequired[int]
