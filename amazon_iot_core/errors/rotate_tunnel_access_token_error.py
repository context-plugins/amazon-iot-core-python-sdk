from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

RotateTunnelAccessTokenErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _RotateTunnelAccessTokenError:
    def map(self, status_code: int, content: bytes) -> RotateTunnelAccessTokenErrorBody:
        match status_code:
            case 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


rotate_tunnel_access_token_error_mapper: Final[
    ErrorMapper[RotateTunnelAccessTokenErrorBody]
] = _RotateTunnelAccessTokenError()
