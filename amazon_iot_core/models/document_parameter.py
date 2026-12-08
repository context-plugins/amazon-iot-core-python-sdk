from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DocumentParameter(SdkBaseModel):
    key: Optional[str] = UNSET
    """Key of the map field containing the patterns that need to be replaced in a managed template job document
    schema."""

    description: Optional[str] = UNSET
    """Description of the map field containing the patterns that need to be replaced in a managed template job document
    schema."""

    regex: Optional[str] = UNSET
    """A regular expression of the patterns that need to be replaced in a managed template job document schema."""

    example: Optional[str] = UNSET
    """An example illustrating a pattern that need to be replaced in a managed template job document schema."""

    optional: Optional[bool] = UNSET
    """Specifies whether a pattern that needs to be replaced in a managed template job document schema is optional or
    required."""


class DocumentParameterDict(TypedDict):
    key: NotRequired[str]
    description: NotRequired[str]
    regex: NotRequired[str]
    example: NotRequired[str]
    optional: NotRequired[bool]
