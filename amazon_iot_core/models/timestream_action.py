from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .timestream_dimension import TimestreamDimension, TimestreamDimensionDict
from .timestream_timestamp import TimestreamTimestamp, TimestreamTimestampDict


class TimestreamAction(SdkBaseModel):
    role_arn: str = Field(alias="roleArn")
    """The ARN of the role that grants permission to write to the Amazon Timestream database table."""

    database_name: str = Field(alias="databaseName")
    """The name of an Amazon Timestream database."""

    table_name: str = Field(alias="tableName")
    """The name of the database table into which to write the measure records."""

    dimensions: list[TimestreamDimension]
    """Metadata attributes of the time series that are written in each measure record."""

    timestamp: Optional[TimestreamTimestamp] = UNSET


class TimestreamActionDict(TypedDict):
    role_arn: str
    database_name: str
    table_name: str
    dimensions: list[TimestreamDimensionDict]
    timestamp: NotRequired[TimestreamTimestampDict]
