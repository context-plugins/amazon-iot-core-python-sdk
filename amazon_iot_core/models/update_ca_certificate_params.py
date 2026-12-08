from __future__ import annotations

from typing import Literal

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class UpdateCaCertificateParams(SdkBaseModel):
    action: Literal["DEACTIVATE"] = "DEACTIVATE"
    """The action that you want to apply to the CA certificate. The only supported value is DEACTIVATE."""


class UpdateCaCertificateParamsDict(TypedDict):
    action: Literal["DEACTIVATE"]
