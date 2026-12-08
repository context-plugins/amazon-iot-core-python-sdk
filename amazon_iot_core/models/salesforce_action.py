from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class SalesforceAction(SdkBaseModel):
    token: str
    """The token used to authenticate access to the Salesforce IoT Cloud Input Stream. The token is available from the
    Salesforce IoT Cloud platform after creation of the Input Stream."""

    url: str
    """The URL exposed by the Salesforce IoT Cloud Input Stream. The URL is available from the Salesforce IoT Cloud
    platform after creation of the Input Stream."""


class SalesforceActionDict(TypedDict):
    token: str
    url: str
