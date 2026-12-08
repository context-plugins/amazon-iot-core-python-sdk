from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class PutItemInput(SdkBaseModel):
    table_name: str = Field(alias="tableName")
    """The table where the message data will be written."""


class PutItemInputDict(TypedDict):
    table_name: str
