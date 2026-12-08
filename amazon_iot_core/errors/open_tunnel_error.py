from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

OpenTunnelErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _OpenTunnelError:
    def map(self, status_code: int, content: bytes) -> OpenTunnelErrorBody:
        match status_code:
            case 403:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


open_tunnel_error_mapper: Final[ErrorMapper[OpenTunnelErrorBody]] = _OpenTunnelError()
