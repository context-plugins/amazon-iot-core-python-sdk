from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeTunnelErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeTunnelError:
    def map(self, status_code: int, content: bytes) -> DescribeTunnelErrorBody:
        match status_code:
            case 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_tunnel_error_mapper: Final[ErrorMapper[DescribeTunnelErrorBody]] = _DescribeTunnelError()
