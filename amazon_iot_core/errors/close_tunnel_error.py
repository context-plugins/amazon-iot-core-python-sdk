from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CloseTunnelErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CloseTunnelError:
    def map(self, status_code: int, content: bytes) -> CloseTunnelErrorBody:
        match status_code:
            case 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


close_tunnel_error_mapper: Final[ErrorMapper[CloseTunnelErrorBody]] = _CloseTunnelError()
