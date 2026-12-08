from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .add_things_to_thing_group_params import AddThingsToThingGroupParams, AddThingsToThingGroupParamsDict
from .enable_io_t_logging_params import EnableIoTLoggingParams, EnableIoTLoggingParamsDict
from .publish_finding_to_sns_params import PublishFindingToSnsParams, PublishFindingToSnsParamsDict
from .replace_default_policy_version_params import (
    ReplaceDefaultPolicyVersionParams,
    ReplaceDefaultPolicyVersionParamsDict,
)
from .update_ca_certificate_params import UpdateCaCertificateParams, UpdateCaCertificateParamsDict
from .update_device_certificate_params import UpdateDeviceCertificateParams, UpdateDeviceCertificateParamsDict


class MitigationActionParams(SdkBaseModel):
    update_device_certificate_params: Optional[UpdateDeviceCertificateParams] = Field(
        default=UNSET, alias="updateDeviceCertificateParams"
    )
    update_ca_certificate_params: Optional[UpdateCaCertificateParams] = Field(
        default=UNSET, alias="updateCACertificateParams"
    )
    add_things_to_thing_group_params: Optional[AddThingsToThingGroupParams] = Field(
        default=UNSET, alias="addThingsToThingGroupParams"
    )
    replace_default_policy_version_params: Optional[ReplaceDefaultPolicyVersionParams] = Field(
        default=UNSET, alias="replaceDefaultPolicyVersionParams"
    )
    enable_io_t_logging_params: Optional[EnableIoTLoggingParams] = Field(default=UNSET, alias="enableIoTLoggingParams")
    publish_finding_to_sns_params: Optional[PublishFindingToSnsParams] = Field(
        default=UNSET, alias="publishFindingToSnsParams"
    )


class MitigationActionParamsDict(TypedDict):
    update_device_certificate_params: NotRequired[UpdateDeviceCertificateParamsDict]
    update_ca_certificate_params: NotRequired[UpdateCaCertificateParamsDict]
    add_things_to_thing_group_params: NotRequired[AddThingsToThingGroupParamsDict]
    replace_default_policy_version_params: NotRequired[ReplaceDefaultPolicyVersionParamsDict]
    enable_io_t_logging_params: NotRequired[EnableIoTLoggingParamsDict]
    publish_finding_to_sns_params: NotRequired[PublishFindingToSnsParamsDict]
