from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CannedAcl(str, Enum):
    """The Amazon S3 canned ACL that controls access to the object identified by the object key. For more information,
    see S3 canned ACLs."""

    PRIVATE = "private"
    PUBLIC_READ = "public-read"
    PUBLIC_READ_WRITE = "public-read-write"
    AWS_EXEC_READ = "aws-exec-read"
    AUTHENTICATED_READ = "authenticated-read"
    BUCKET_OWNER_READ = "bucket-owner-read"
    BUCKET_OWNER_FULL_CONTROL = "bucket-owner-full-control"
    LOG_DELIVERY_WRITE = "log-delivery-write"

    __str__ = str.__str__


CannedAclOrStr: TypeAlias = Annotated[CannedAcl | str, open_enum_validator(CannedAcl)]
