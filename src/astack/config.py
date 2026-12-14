"""Pipeline configuration: which agent plays which role.

Defaults work with no config file. An ``astack.toml`` at the repository root can
override agent commands or role assignments:

    [roles]
    test_writer = "codex"
    builder = "claude"
    reviewer = "codex"

    [agents.myagent]
    command = ["myagent", "run", "{prompt}"]
"""

from __future__ import annotations

import sys
from dataclasses import dataclass
from pathlib import Path
from typing import cast

from astack.errors import AstackError

if sys.version_info >= (3, 11):
    import tomllib
else:  # pragma: no cover
    import tomli as tomllib

CONFIG_FILE = "astack.toml"
PROMPT_PLACEHOLDER = "{prompt}"

DEFAULT_AGENTS: dict[str, list[str]] = {
    "claude": [
        "claude",
        "-p",
        "--permission-mode",
        "bypassPermissions",
        PROMPT_PLACEHOLDER,
    ],
    "codex": [
        "codex",
        "exec",
        "-s",
        "workspace-write",
        "--approve-for-me",
        PROMPT_PLACEHOLDER,
    ],
    "gemini": ["gemini", "-p", PROMPT_PLACEHOLDER],
}
DEFAULT_ROLES: dict[str, str] = {
    "test_writer": "codex",
    "builder": "claude",
    "reviewer": "codex",
}


class ConfigError(AstackError):
    """Raised when astack.toml is invalid."""


@dataclass(frozen=True)
class Config:
    agents: dict[str, list[str]]
    roles: dict[str, str]

    def command_for(self, role: str) -> tuple[str, list[str]]:
        """Return the agent name and command template assigned to a role."""
        if role not in self.roles:
            raise ConfigError(f"unknown role: {role}")
        name = self.roles[role]
        return name, list(self.agents[name])


def _parse_agents(raw: object) -> dict[str, list[str]]:
    if not isinstance(raw, dict):
        raise ConfigError("[agents] must be a table")
    agents: dict[str, list[str]] = {}
    for name, spec in cast("dict[str, object]", raw).items():
        if not isinstance(spec, dict):
            raise ConfigError(f"[agents.{name}] must be a table")
        command = cast("dict[str, object]", spec).get("command")
        if not isinstance(command, list) or not command:
            raise ConfigError(f"[agents.{name}] needs a non-empty 'command' list")
        parts = cast("list[object]", command)
        if not all(isinstance(part, str) for part in parts):
            raise ConfigError(f"[agents.{name}] command entries must be strings")
        strings = cast("list[str]", parts)
        if strings.count(PROMPT_PLACEHOLDER) != 1:
            raise ConfigError(
                f"[agents.{name}] command must contain {PROMPT_PLACEHOLDER!r} "
                "exactly once, as its own entry"
            )
        agents[name] = strings
    return agents


def _parse_roles(raw: object) -> dict[str, str]:
    if not isinstance(raw, dict):
        raise ConfigError("[roles] must be a table")
    roles: dict[str, str] = {}
    for role, agent in cast("dict[str, object]", raw).items():
        if role not in DEFAULT_ROLES:
            raise ConfigError(f"unknown role in [roles]: {role}")
        if not isinstance(agent, str):
            raise ConfigError(f"role {role} must name an agent")
        roles[role] = agent
    return roles


def _validate(agents: dict[str, list[str]], roles: dict[str, str]) -> None:
    for role, agent in roles.items():
        if agent not in agents:
            raise ConfigError(f"role {role} uses unknown agent: {agent}")
    if roles["test_writer"] == roles["builder"]:
        raise ConfigError("test_writer and builder must be different agents")
    if roles["reviewer"] == roles["builder"]:
        raise ConfigError("reviewer and builder must be different agents")


def load_config(root: Path) -> Config:
    agents = {name: list(cmd) for name, cmd in DEFAULT_AGENTS.items()}
    roles = dict(DEFAULT_ROLES)
    path = root / CONFIG_FILE
    if path.exists():
        try:
            raw = tomllib.loads(path.read_text(encoding="utf-8"))
        except tomllib.TOMLDecodeError as exc:
            raise ConfigError(f"{CONFIG_FILE} is not valid TOML: {exc}") from exc
        agents.update(_parse_agents(raw.get("agents", {})))
        roles.update(_parse_roles(raw.get("roles", {})))
    _validate(agents, roles)
    return Config(agents=agents, roles=roles)
