from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .code_signing import CodeSigning, CodeSigningDict
from .file_location import FileLocation, FileLocationDict


class OtaUpdateFile(SdkBaseModel):
    file_name: Optional[str] = Field(default=UNSET, alias="fileName")
    """The name of the file."""

    file_type: Optional[int] = Field(default=UNSET, alias="fileType")
    """An integer value you can include in the job document to allow your devices to identify the type of file received
    from the cloud."""

    file_version: Optional[str] = Field(default=UNSET, alias="fileVersion")
    """The file version."""

    file_location: Optional[FileLocation] = Field(default=UNSET, alias="fileLocation")
    code_signing: Optional[CodeSigning] = Field(default=UNSET, alias="codeSigning")
    attributes: Optional[dict[str, str]] = UNSET
    """A list of name-attribute pairs. They won't be sent to devices as a part of the Job document."""


class OtaUpdateFileDict(TypedDict):
    file_name: NotRequired[str]
    file_type: NotRequired[int]
    file_version: NotRequired[str]
    file_location: NotRequired[FileLocationDict]
    code_signing: NotRequired[CodeSigningDict]
    attributes: NotRequired[dict[str, str]]
