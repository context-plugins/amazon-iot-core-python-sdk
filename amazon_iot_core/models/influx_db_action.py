from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.timestamp_unit import TimestampUnitOrStr
from .influx_db_batch_config import InfluxDbBatchConfig, InfluxDbBatchConfigDict


class InfluxDbAction(SdkBaseModel):
    destination_arn: str = Field(alias="destinationArn")
    """The ARN of the InfluxDB topic rule destination that identifies the InfluxDB instance to write to."""

    role_arn: str = Field(alias="roleArn")
    """The ARN of the role that grants permission to retrieve the InfluxDB API token from Amazon Web Services Secrets
    Manager."""

    database_name: str = Field(alias="databaseName")
    """The name of the InfluxDB database to write to. In InfluxDB 2, this is the name of the bucket."""

    table_name: str = Field(alias="tableName")
    """The name of the table to write the data point to. This is the measurement name of the InfluxDB line protocol
    record. Accepts substitution templates."""

    organization: Optional[str] = UNSET
    """The name of the InfluxDB organization that owns the database. A write to an InfluxDB 2 instance fails if this
    value isn't set. This value isn't used when the destination is an InfluxDB 3 instance."""

    tags: Optional[dict[str, str]] = UNSET
    """The set of tags to write with each data point. Tags are the indexed metadata of an InfluxDB data point. Tag names
    and tag values accept substitution templates. A tag name can't use the @{...} per-element form. A tag name must
    resolve to the same value for every element of an array payload."""

    timestamp_unit: Optional[TimestampUnitOrStr] = Field(default=UNSET, alias="timestampUnit")
    """The precision of the timestamp written with each data point. Valid values are s (seconds), ms (milliseconds), us
    (microseconds), and ns (nanoseconds). If omitted, the topic rule action uses ms."""

    batch_config: Optional[InfluxDbBatchConfig] = Field(default=UNSET, alias="batchConfig")


class InfluxDbActionDict(TypedDict):
    destination_arn: str
    role_arn: str
    database_name: str
    table_name: str
    organization: NotRequired[str]
    tags: NotRequired[dict[str, str]]
    timestamp_unit: NotRequired[TimestampUnitOrStr]
    batch_config: NotRequired[InfluxDbBatchConfigDict]
