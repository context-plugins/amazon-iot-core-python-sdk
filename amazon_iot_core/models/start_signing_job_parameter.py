from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .destination import Destination, DestinationDict
from .signing_profile_parameter import SigningProfileParameter, SigningProfileParameterDict


class StartSigningJobParameter(SdkBaseModel):
    signing_profile_parameter: Optional[SigningProfileParameter] = Field(default=UNSET, alias="signingProfileParameter")
    signing_profile_name: Optional[str] = Field(default=UNSET, alias="signingProfileName")
    """The code-signing profile name."""

    destination: Optional[Destination] = UNSET


class StartSigningJobParameterDict(TypedDict):
    signing_profile_parameter: NotRequired[SigningProfileParameterDict]
    signing_profile_name: NotRequired[str]
    destination: NotRequired[DestinationDict]
