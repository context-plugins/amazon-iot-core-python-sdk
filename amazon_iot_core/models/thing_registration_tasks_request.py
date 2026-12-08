from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ThingRegistrationTasksRequest(SdkBaseModel):
    template_body: str = Field(alias="templateBody")
    """The provisioning template."""

    input_file_bucket: str = Field(alias="inputFileBucket")
    """The S3 bucket that contains the input file."""

    input_file_key: str = Field(alias="inputFileKey")
    """The name of input file within the S3 bucket. This file contains a newline delimited JSON file. Each line contains
    the parameter values to provision one device (thing)."""

    role_arn: str = Field(alias="roleArn")
    """The IAM role ARN that grants permission the input file."""


class ThingRegistrationTasksRequestDict(TypedDict):
    template_body: str
    input_file_bucket: str
    input_file_key: str
    role_arn: str
