from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeAwsIoTProvisioningTemplatesApi(str, Enum):
    """The type you define in a provisioning template. You can create a template with only one type. You can't change
    the template type after its creation. The default value is FLEET_PROVISIONING. For more information about
    provisioning template, see: Provisioning template."""

    FLEET_PROVISIONING = "FLEET_PROVISIONING"
    JITP = "JITP"

    __str__ = str.__str__


TypeAwsIoTProvisioningTemplatesApiOrStr: TypeAlias = Annotated[
    TypeAwsIoTProvisioningTemplatesApi | str, open_enum_validator(TypeAwsIoTProvisioningTemplatesApi)
]
