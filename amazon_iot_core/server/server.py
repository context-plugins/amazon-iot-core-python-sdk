from __future__ import annotations

from dataclasses import dataclass

from ..core import UrlTemplate
from .server_config import ServerConfig


@dataclass(frozen=True, slots=True)
class Server:
    config: ServerConfig

    def default(self, path: str) -> UrlTemplate:
        return self.config.default.resolve(path)

    def secondary(self, path: str) -> UrlTemplate:
        return self.config.secondary.resolve(path)

    def secondary_aws_io_t_jobs_api(self, path: str) -> UrlTemplate:
        return self.config.secondary_aws_io_t_jobs_api.resolve(path)

    def tertiary(self, path: str) -> UrlTemplate:
        return self.config.tertiary.resolve(path)

    def quaternary(self, path: str) -> UrlTemplate:
        return self.config.quaternary.resolve(path)

    def quinary(self, path: str) -> UrlTemplate:
        return self.config.quinary.resolve(path)
