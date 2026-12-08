from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .behavior import Behavior, BehaviorDict


class SecurityProfileBehaviorsValidateRequest(SdkBaseModel):
    behaviors: list[Behavior]
    """Specifies the behaviors that, when violated by a device (thing), cause an alert."""


class SecurityProfileBehaviorsValidateRequestDict(TypedDict):
    behaviors: list[BehaviorDict]
