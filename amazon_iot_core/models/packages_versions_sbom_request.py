from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .sbom import Sbom, SbomDict


class PackagesVersionsSbomRequest(SdkBaseModel):
    sbom: Sbom


class PackagesVersionsSbomRequestDict(TypedDict):
    sbom: SbomDict
