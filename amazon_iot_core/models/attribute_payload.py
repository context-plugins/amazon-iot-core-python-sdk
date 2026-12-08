from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AttributePayload(SdkBaseModel):
    attributes: Optional[dict[str, str]] = UNSET
    r"""A JSON string containing up to three key-value pair in JSON format. For example:
    {\"attributes\":{\"string1\":\"string2\"}}"""

    merge: Optional[bool] = UNSET
    """Specifies whether the list of attributes provided in the AttributePayload is merged with the attributes stored in
    the registry, instead of overwriting them. To remove an attribute, call UpdateThing with an empty attribute value.
    The merge attribute is only valid when calling UpdateThing or UpdateThingGroup."""


class AttributePayloadDict(TypedDict):
    attributes: NotRequired[dict[str, str]]
    merge: NotRequired[bool]
