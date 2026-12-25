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
from mutmut.mutation.trampoline import wrap_in_trampoline as _mutmut_mutated, MutantDict


from mutmut.mutation.trampoline import get_class_attribute as _mutmut_get_class_attribute


class ConfigError(AstackError):
    """Raised when astack.toml is invalid."""
mutants_xǁConfigǁcommand_for__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@dataclass(frozen=True)
class Config:
    agents: dict[str, list[str]]
    roles: dict[str, str]

    @_mutmut_mutated(mutants_xǁConfigǁcommand_for__mutmut)
    def command_for(self, role: str) -> tuple[str, list[str]]:
        """Return the agent name and command template assigned to a role."""
        if role not in self.roles:
            raise ConfigError(f"unknown role: {role}")
        name = self.roles[role]
        return name, list(self.agents[name])

    def xǁConfigǁcommand_for__mutmut_orig(self, role: str) -> tuple[str, list[str]]:
        """Return the agent name and command template assigned to a role."""
        if role not in self.roles:
            raise ConfigError(f"unknown role: {role}")
        name = self.roles[role]
        return name, list(self.agents[name])

    def xǁConfigǁcommand_for__mutmut_1(self, role: str) -> tuple[str, list[str]]:
        """Return the agent name and command template assigned to a role."""
        if role in self.roles:
            raise ConfigError(f"unknown role: {role}")
        name = self.roles[role]
        return name, list(self.agents[name])

    def xǁConfigǁcommand_for__mutmut_2(self, role: str) -> tuple[str, list[str]]:
        """Return the agent name and command template assigned to a role."""
        if role not in self.roles:
            raise ConfigError(None)
        name = self.roles[role]
        return name, list(self.agents[name])

    def xǁConfigǁcommand_for__mutmut_3(self, role: str) -> tuple[str, list[str]]:
        """Return the agent name and command template assigned to a role."""
        if role not in self.roles:
            raise ConfigError(f"unknown role: {role}")
        name = None
        return name, list(self.agents[name])

    def xǁConfigǁcommand_for__mutmut_4(self, role: str) -> tuple[str, list[str]]:
        """Return the agent name and command template assigned to a role."""
        if role not in self.roles:
            raise ConfigError(f"unknown role: {role}")
        name = self.roles[role]
        return name, list(None)

mutants_xǁConfigǁcommand_for__mutmut['_mutmut_orig'] = _mutmut_get_class_attribute(Config, 'xǁConfigǁcommand_for__mutmut_orig') # type: ignore # mutmut generated
mutants_xǁConfigǁcommand_for__mutmut['xǁConfigǁcommand_for__mutmut_1'] = _mutmut_get_class_attribute(Config, 'xǁConfigǁcommand_for__mutmut_1') # type: ignore # mutmut generated
mutants_xǁConfigǁcommand_for__mutmut['xǁConfigǁcommand_for__mutmut_2'] = _mutmut_get_class_attribute(Config, 'xǁConfigǁcommand_for__mutmut_2') # type: ignore # mutmut generated
mutants_xǁConfigǁcommand_for__mutmut['xǁConfigǁcommand_for__mutmut_3'] = _mutmut_get_class_attribute(Config, 'xǁConfigǁcommand_for__mutmut_3') # type: ignore # mutmut generated
mutants_xǁConfigǁcommand_for__mutmut['xǁConfigǁcommand_for__mutmut_4'] = _mutmut_get_class_attribute(Config, 'xǁConfigǁcommand_for__mutmut_4') # type: ignore # mutmut generated
mutants_x__parse_agents__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x__parse_agents__mutmut)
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


def x__parse_agents__mutmut_orig(raw: object) -> dict[str, list[str]]:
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


def x__parse_agents__mutmut_1(raw: object) -> dict[str, list[str]]:
    if isinstance(raw, dict):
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


def x__parse_agents__mutmut_2(raw: object) -> dict[str, list[str]]:
    if not isinstance(raw, dict):
        raise ConfigError(None)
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


def x__parse_agents__mutmut_3(raw: object) -> dict[str, list[str]]:
    if not isinstance(raw, dict):
        raise ConfigError("XX[agents] must be a tableXX")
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


def x__parse_agents__mutmut_4(raw: object) -> dict[str, list[str]]:
    if not isinstance(raw, dict):
        raise ConfigError("[AGENTS] MUST BE A TABLE")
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


def x__parse_agents__mutmut_5(raw: object) -> dict[str, list[str]]:
    if not isinstance(raw, dict):
        raise ConfigError("[agents] must be a table")
    agents: dict[str, list[str]] = None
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


def x__parse_agents__mutmut_6(raw: object) -> dict[str, list[str]]:
    if not isinstance(raw, dict):
        raise ConfigError("[agents] must be a table")
    agents: dict[str, list[str]] = {}
    for name, spec in cast(None, raw).items():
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


def x__parse_agents__mutmut_7(raw: object) -> dict[str, list[str]]:
    if not isinstance(raw, dict):
        raise ConfigError("[agents] must be a table")
    agents: dict[str, list[str]] = {}
    for name, spec in cast("dict[str, object]", None).items():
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


def x__parse_agents__mutmut_8(raw: object) -> dict[str, list[str]]:
    if not isinstance(raw, dict):
        raise ConfigError("[agents] must be a table")
    agents: dict[str, list[str]] = {}
    for name, spec in cast(raw).items():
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


def x__parse_agents__mutmut_9(raw: object) -> dict[str, list[str]]:
    if not isinstance(raw, dict):
        raise ConfigError("[agents] must be a table")
    agents: dict[str, list[str]] = {}
    for name, spec in cast("dict[str, object]", ).items():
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


def x__parse_agents__mutmut_10(raw: object) -> dict[str, list[str]]:
    if not isinstance(raw, dict):
        raise ConfigError("[agents] must be a table")
    agents: dict[str, list[str]] = {}
    for name, spec in cast("XXdict[str, object]XX", raw).items():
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


def x__parse_agents__mutmut_11(raw: object) -> dict[str, list[str]]:
    if not isinstance(raw, dict):
        raise ConfigError("[agents] must be a table")
    agents: dict[str, list[str]] = {}
    for name, spec in cast("DICT[STR, OBJECT]", raw).items():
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


def x__parse_agents__mutmut_12(raw: object) -> dict[str, list[str]]:
    if not isinstance(raw, dict):
        raise ConfigError("[agents] must be a table")
    agents: dict[str, list[str]] = {}
    for name, spec in cast("dict[str, object]", raw).items():
        if isinstance(spec, dict):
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


def x__parse_agents__mutmut_13(raw: object) -> dict[str, list[str]]:
    if not isinstance(raw, dict):
        raise ConfigError("[agents] must be a table")
    agents: dict[str, list[str]] = {}
    for name, spec in cast("dict[str, object]", raw).items():
        if not isinstance(spec, dict):
            raise ConfigError(None)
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


def x__parse_agents__mutmut_14(raw: object) -> dict[str, list[str]]:
    if not isinstance(raw, dict):
        raise ConfigError("[agents] must be a table")
    agents: dict[str, list[str]] = {}
    for name, spec in cast("dict[str, object]", raw).items():
        if not isinstance(spec, dict):
            raise ConfigError(f"[agents.{name}] must be a table")
        command = None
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


def x__parse_agents__mutmut_15(raw: object) -> dict[str, list[str]]:
    if not isinstance(raw, dict):
        raise ConfigError("[agents] must be a table")
    agents: dict[str, list[str]] = {}
    for name, spec in cast("dict[str, object]", raw).items():
        if not isinstance(spec, dict):
            raise ConfigError(f"[agents.{name}] must be a table")
        command = cast("dict[str, object]", spec).get(None)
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


def x__parse_agents__mutmut_16(raw: object) -> dict[str, list[str]]:
    if not isinstance(raw, dict):
        raise ConfigError("[agents] must be a table")
    agents: dict[str, list[str]] = {}
    for name, spec in cast("dict[str, object]", raw).items():
        if not isinstance(spec, dict):
            raise ConfigError(f"[agents.{name}] must be a table")
        command = cast(None, spec).get("command")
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


def x__parse_agents__mutmut_17(raw: object) -> dict[str, list[str]]:
    if not isinstance(raw, dict):
        raise ConfigError("[agents] must be a table")
    agents: dict[str, list[str]] = {}
    for name, spec in cast("dict[str, object]", raw).items():
        if not isinstance(spec, dict):
            raise ConfigError(f"[agents.{name}] must be a table")
        command = cast("dict[str, object]", None).get("command")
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


def x__parse_agents__mutmut_18(raw: object) -> dict[str, list[str]]:
    if not isinstance(raw, dict):
        raise ConfigError("[agents] must be a table")
    agents: dict[str, list[str]] = {}
    for name, spec in cast("dict[str, object]", raw).items():
        if not isinstance(spec, dict):
            raise ConfigError(f"[agents.{name}] must be a table")
        command = cast(spec).get("command")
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


def x__parse_agents__mutmut_19(raw: object) -> dict[str, list[str]]:
    if not isinstance(raw, dict):
        raise ConfigError("[agents] must be a table")
    agents: dict[str, list[str]] = {}
    for name, spec in cast("dict[str, object]", raw).items():
        if not isinstance(spec, dict):
            raise ConfigError(f"[agents.{name}] must be a table")
        command = cast("dict[str, object]", ).get("command")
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


def x__parse_agents__mutmut_20(raw: object) -> dict[str, list[str]]:
    if not isinstance(raw, dict):
        raise ConfigError("[agents] must be a table")
    agents: dict[str, list[str]] = {}
    for name, spec in cast("dict[str, object]", raw).items():
        if not isinstance(spec, dict):
            raise ConfigError(f"[agents.{name}] must be a table")
        command = cast("XXdict[str, object]XX", spec).get("command")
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


def x__parse_agents__mutmut_21(raw: object) -> dict[str, list[str]]:
    if not isinstance(raw, dict):
        raise ConfigError("[agents] must be a table")
    agents: dict[str, list[str]] = {}
    for name, spec in cast("dict[str, object]", raw).items():
        if not isinstance(spec, dict):
            raise ConfigError(f"[agents.{name}] must be a table")
        command = cast("DICT[STR, OBJECT]", spec).get("command")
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


def x__parse_agents__mutmut_22(raw: object) -> dict[str, list[str]]:
    if not isinstance(raw, dict):
        raise ConfigError("[agents] must be a table")
    agents: dict[str, list[str]] = {}
    for name, spec in cast("dict[str, object]", raw).items():
        if not isinstance(spec, dict):
            raise ConfigError(f"[agents.{name}] must be a table")
        command = cast("dict[str, object]", spec).get("XXcommandXX")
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


def x__parse_agents__mutmut_23(raw: object) -> dict[str, list[str]]:
    if not isinstance(raw, dict):
        raise ConfigError("[agents] must be a table")
    agents: dict[str, list[str]] = {}
    for name, spec in cast("dict[str, object]", raw).items():
        if not isinstance(spec, dict):
            raise ConfigError(f"[agents.{name}] must be a table")
        command = cast("dict[str, object]", spec).get("COMMAND")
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


def x__parse_agents__mutmut_24(raw: object) -> dict[str, list[str]]:
    if not isinstance(raw, dict):
        raise ConfigError("[agents] must be a table")
    agents: dict[str, list[str]] = {}
    for name, spec in cast("dict[str, object]", raw).items():
        if not isinstance(spec, dict):
            raise ConfigError(f"[agents.{name}] must be a table")
        command = cast("dict[str, object]", spec).get("command")
        if not isinstance(command, list) and not command:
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


def x__parse_agents__mutmut_25(raw: object) -> dict[str, list[str]]:
    if not isinstance(raw, dict):
        raise ConfigError("[agents] must be a table")
    agents: dict[str, list[str]] = {}
    for name, spec in cast("dict[str, object]", raw).items():
        if not isinstance(spec, dict):
            raise ConfigError(f"[agents.{name}] must be a table")
        command = cast("dict[str, object]", spec).get("command")
        if isinstance(command, list) or not command:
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


def x__parse_agents__mutmut_26(raw: object) -> dict[str, list[str]]:
    if not isinstance(raw, dict):
        raise ConfigError("[agents] must be a table")
    agents: dict[str, list[str]] = {}
    for name, spec in cast("dict[str, object]", raw).items():
        if not isinstance(spec, dict):
            raise ConfigError(f"[agents.{name}] must be a table")
        command = cast("dict[str, object]", spec).get("command")
        if not isinstance(command, list) or command:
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


def x__parse_agents__mutmut_27(raw: object) -> dict[str, list[str]]:
    if not isinstance(raw, dict):
        raise ConfigError("[agents] must be a table")
    agents: dict[str, list[str]] = {}
    for name, spec in cast("dict[str, object]", raw).items():
        if not isinstance(spec, dict):
            raise ConfigError(f"[agents.{name}] must be a table")
        command = cast("dict[str, object]", spec).get("command")
        if not isinstance(command, list) or not command:
            raise ConfigError(None)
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


def x__parse_agents__mutmut_28(raw: object) -> dict[str, list[str]]:
    if not isinstance(raw, dict):
        raise ConfigError("[agents] must be a table")
    agents: dict[str, list[str]] = {}
    for name, spec in cast("dict[str, object]", raw).items():
        if not isinstance(spec, dict):
            raise ConfigError(f"[agents.{name}] must be a table")
        command = cast("dict[str, object]", spec).get("command")
        if not isinstance(command, list) or not command:
            raise ConfigError(f"[agents.{name}] needs a non-empty 'command' list")
        parts = None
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


def x__parse_agents__mutmut_29(raw: object) -> dict[str, list[str]]:
    if not isinstance(raw, dict):
        raise ConfigError("[agents] must be a table")
    agents: dict[str, list[str]] = {}
    for name, spec in cast("dict[str, object]", raw).items():
        if not isinstance(spec, dict):
            raise ConfigError(f"[agents.{name}] must be a table")
        command = cast("dict[str, object]", spec).get("command")
        if not isinstance(command, list) or not command:
            raise ConfigError(f"[agents.{name}] needs a non-empty 'command' list")
        parts = cast(None, command)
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


def x__parse_agents__mutmut_30(raw: object) -> dict[str, list[str]]:
    if not isinstance(raw, dict):
        raise ConfigError("[agents] must be a table")
    agents: dict[str, list[str]] = {}
    for name, spec in cast("dict[str, object]", raw).items():
        if not isinstance(spec, dict):
            raise ConfigError(f"[agents.{name}] must be a table")
        command = cast("dict[str, object]", spec).get("command")
        if not isinstance(command, list) or not command:
            raise ConfigError(f"[agents.{name}] needs a non-empty 'command' list")
        parts = cast("list[object]", None)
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


def x__parse_agents__mutmut_31(raw: object) -> dict[str, list[str]]:
    if not isinstance(raw, dict):
        raise ConfigError("[agents] must be a table")
    agents: dict[str, list[str]] = {}
    for name, spec in cast("dict[str, object]", raw).items():
        if not isinstance(spec, dict):
            raise ConfigError(f"[agents.{name}] must be a table")
        command = cast("dict[str, object]", spec).get("command")
        if not isinstance(command, list) or not command:
            raise ConfigError(f"[agents.{name}] needs a non-empty 'command' list")
        parts = cast(command)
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


def x__parse_agents__mutmut_32(raw: object) -> dict[str, list[str]]:
    if not isinstance(raw, dict):
        raise ConfigError("[agents] must be a table")
    agents: dict[str, list[str]] = {}
    for name, spec in cast("dict[str, object]", raw).items():
        if not isinstance(spec, dict):
            raise ConfigError(f"[agents.{name}] must be a table")
        command = cast("dict[str, object]", spec).get("command")
        if not isinstance(command, list) or not command:
            raise ConfigError(f"[agents.{name}] needs a non-empty 'command' list")
        parts = cast("list[object]", )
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


def x__parse_agents__mutmut_33(raw: object) -> dict[str, list[str]]:
    if not isinstance(raw, dict):
        raise ConfigError("[agents] must be a table")
    agents: dict[str, list[str]] = {}
    for name, spec in cast("dict[str, object]", raw).items():
        if not isinstance(spec, dict):
            raise ConfigError(f"[agents.{name}] must be a table")
        command = cast("dict[str, object]", spec).get("command")
        if not isinstance(command, list) or not command:
            raise ConfigError(f"[agents.{name}] needs a non-empty 'command' list")
        parts = cast("XXlist[object]XX", command)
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


def x__parse_agents__mutmut_34(raw: object) -> dict[str, list[str]]:
    if not isinstance(raw, dict):
        raise ConfigError("[agents] must be a table")
    agents: dict[str, list[str]] = {}
    for name, spec in cast("dict[str, object]", raw).items():
        if not isinstance(spec, dict):
            raise ConfigError(f"[agents.{name}] must be a table")
        command = cast("dict[str, object]", spec).get("command")
        if not isinstance(command, list) or not command:
            raise ConfigError(f"[agents.{name}] needs a non-empty 'command' list")
        parts = cast("LIST[OBJECT]", command)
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


def x__parse_agents__mutmut_35(raw: object) -> dict[str, list[str]]:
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
        if all(isinstance(part, str) for part in parts):
            raise ConfigError(f"[agents.{name}] command entries must be strings")
        strings = cast("list[str]", parts)
        if strings.count(PROMPT_PLACEHOLDER) != 1:
            raise ConfigError(
                f"[agents.{name}] command must contain {PROMPT_PLACEHOLDER!r} "
                "exactly once, as its own entry"
            )
        agents[name] = strings
    return agents


def x__parse_agents__mutmut_36(raw: object) -> dict[str, list[str]]:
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
        if not all(None):
            raise ConfigError(f"[agents.{name}] command entries must be strings")
        strings = cast("list[str]", parts)
        if strings.count(PROMPT_PLACEHOLDER) != 1:
            raise ConfigError(
                f"[agents.{name}] command must contain {PROMPT_PLACEHOLDER!r} "
                "exactly once, as its own entry"
            )
        agents[name] = strings
    return agents


def x__parse_agents__mutmut_37(raw: object) -> dict[str, list[str]]:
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
            raise ConfigError(None)
        strings = cast("list[str]", parts)
        if strings.count(PROMPT_PLACEHOLDER) != 1:
            raise ConfigError(
                f"[agents.{name}] command must contain {PROMPT_PLACEHOLDER!r} "
                "exactly once, as its own entry"
            )
        agents[name] = strings
    return agents


def x__parse_agents__mutmut_38(raw: object) -> dict[str, list[str]]:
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
        strings = None
        if strings.count(PROMPT_PLACEHOLDER) != 1:
            raise ConfigError(
                f"[agents.{name}] command must contain {PROMPT_PLACEHOLDER!r} "
                "exactly once, as its own entry"
            )
        agents[name] = strings
    return agents


def x__parse_agents__mutmut_39(raw: object) -> dict[str, list[str]]:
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
        strings = cast(None, parts)
        if strings.count(PROMPT_PLACEHOLDER) != 1:
            raise ConfigError(
                f"[agents.{name}] command must contain {PROMPT_PLACEHOLDER!r} "
                "exactly once, as its own entry"
            )
        agents[name] = strings
    return agents


def x__parse_agents__mutmut_40(raw: object) -> dict[str, list[str]]:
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
        strings = cast("list[str]", None)
        if strings.count(PROMPT_PLACEHOLDER) != 1:
            raise ConfigError(
                f"[agents.{name}] command must contain {PROMPT_PLACEHOLDER!r} "
                "exactly once, as its own entry"
            )
        agents[name] = strings
    return agents


def x__parse_agents__mutmut_41(raw: object) -> dict[str, list[str]]:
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
        strings = cast(parts)
        if strings.count(PROMPT_PLACEHOLDER) != 1:
            raise ConfigError(
                f"[agents.{name}] command must contain {PROMPT_PLACEHOLDER!r} "
                "exactly once, as its own entry"
            )
        agents[name] = strings
    return agents


def x__parse_agents__mutmut_42(raw: object) -> dict[str, list[str]]:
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
        strings = cast("list[str]", )
        if strings.count(PROMPT_PLACEHOLDER) != 1:
            raise ConfigError(
                f"[agents.{name}] command must contain {PROMPT_PLACEHOLDER!r} "
                "exactly once, as its own entry"
            )
        agents[name] = strings
    return agents


def x__parse_agents__mutmut_43(raw: object) -> dict[str, list[str]]:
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
        strings = cast("XXlist[str]XX", parts)
        if strings.count(PROMPT_PLACEHOLDER) != 1:
            raise ConfigError(
                f"[agents.{name}] command must contain {PROMPT_PLACEHOLDER!r} "
                "exactly once, as its own entry"
            )
        agents[name] = strings
    return agents


def x__parse_agents__mutmut_44(raw: object) -> dict[str, list[str]]:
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
        strings = cast("LIST[STR]", parts)
        if strings.count(PROMPT_PLACEHOLDER) != 1:
            raise ConfigError(
                f"[agents.{name}] command must contain {PROMPT_PLACEHOLDER!r} "
                "exactly once, as its own entry"
            )
        agents[name] = strings
    return agents


def x__parse_agents__mutmut_45(raw: object) -> dict[str, list[str]]:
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
        if strings.count(None) != 1:
            raise ConfigError(
                f"[agents.{name}] command must contain {PROMPT_PLACEHOLDER!r} "
                "exactly once, as its own entry"
            )
        agents[name] = strings
    return agents


def x__parse_agents__mutmut_46(raw: object) -> dict[str, list[str]]:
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
        if strings.count(PROMPT_PLACEHOLDER) == 1:
            raise ConfigError(
                f"[agents.{name}] command must contain {PROMPT_PLACEHOLDER!r} "
                "exactly once, as its own entry"
            )
        agents[name] = strings
    return agents


def x__parse_agents__mutmut_47(raw: object) -> dict[str, list[str]]:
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
        if strings.count(PROMPT_PLACEHOLDER) != 2:
            raise ConfigError(
                f"[agents.{name}] command must contain {PROMPT_PLACEHOLDER!r} "
                "exactly once, as its own entry"
            )
        agents[name] = strings
    return agents


def x__parse_agents__mutmut_48(raw: object) -> dict[str, list[str]]:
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
                None
            )
        agents[name] = strings
    return agents


def x__parse_agents__mutmut_49(raw: object) -> dict[str, list[str]]:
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
                "XXexactly once, as its own entryXX"
            )
        agents[name] = strings
    return agents


def x__parse_agents__mutmut_50(raw: object) -> dict[str, list[str]]:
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
                "EXACTLY ONCE, AS ITS OWN ENTRY"
            )
        agents[name] = strings
    return agents


def x__parse_agents__mutmut_51(raw: object) -> dict[str, list[str]]:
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
        agents[name] = None
    return agents

mutants_x__parse_agents__mutmut['_mutmut_orig'] = x__parse_agents__mutmut_orig # type: ignore # mutmut generated
mutants_x__parse_agents__mutmut['x__parse_agents__mutmut_1'] = x__parse_agents__mutmut_1 # type: ignore # mutmut generated
mutants_x__parse_agents__mutmut['x__parse_agents__mutmut_2'] = x__parse_agents__mutmut_2 # type: ignore # mutmut generated
mutants_x__parse_agents__mutmut['x__parse_agents__mutmut_3'] = x__parse_agents__mutmut_3 # type: ignore # mutmut generated
mutants_x__parse_agents__mutmut['x__parse_agents__mutmut_4'] = x__parse_agents__mutmut_4 # type: ignore # mutmut generated
mutants_x__parse_agents__mutmut['x__parse_agents__mutmut_5'] = x__parse_agents__mutmut_5 # type: ignore # mutmut generated
mutants_x__parse_agents__mutmut['x__parse_agents__mutmut_6'] = x__parse_agents__mutmut_6 # type: ignore # mutmut generated
mutants_x__parse_agents__mutmut['x__parse_agents__mutmut_7'] = x__parse_agents__mutmut_7 # type: ignore # mutmut generated
mutants_x__parse_agents__mutmut['x__parse_agents__mutmut_8'] = x__parse_agents__mutmut_8 # type: ignore # mutmut generated
mutants_x__parse_agents__mutmut['x__parse_agents__mutmut_9'] = x__parse_agents__mutmut_9 # type: ignore # mutmut generated
mutants_x__parse_agents__mutmut['x__parse_agents__mutmut_10'] = x__parse_agents__mutmut_10 # type: ignore # mutmut generated
mutants_x__parse_agents__mutmut['x__parse_agents__mutmut_11'] = x__parse_agents__mutmut_11 # type: ignore # mutmut generated
mutants_x__parse_agents__mutmut['x__parse_agents__mutmut_12'] = x__parse_agents__mutmut_12 # type: ignore # mutmut generated
mutants_x__parse_agents__mutmut['x__parse_agents__mutmut_13'] = x__parse_agents__mutmut_13 # type: ignore # mutmut generated
mutants_x__parse_agents__mutmut['x__parse_agents__mutmut_14'] = x__parse_agents__mutmut_14 # type: ignore # mutmut generated
mutants_x__parse_agents__mutmut['x__parse_agents__mutmut_15'] = x__parse_agents__mutmut_15 # type: ignore # mutmut generated
mutants_x__parse_agents__mutmut['x__parse_agents__mutmut_16'] = x__parse_agents__mutmut_16 # type: ignore # mutmut generated
mutants_x__parse_agents__mutmut['x__parse_agents__mutmut_17'] = x__parse_agents__mutmut_17 # type: ignore # mutmut generated
mutants_x__parse_agents__mutmut['x__parse_agents__mutmut_18'] = x__parse_agents__mutmut_18 # type: ignore # mutmut generated
mutants_x__parse_agents__mutmut['x__parse_agents__mutmut_19'] = x__parse_agents__mutmut_19 # type: ignore # mutmut generated
mutants_x__parse_agents__mutmut['x__parse_agents__mutmut_20'] = x__parse_agents__mutmut_20 # type: ignore # mutmut generated
mutants_x__parse_agents__mutmut['x__parse_agents__mutmut_21'] = x__parse_agents__mutmut_21 # type: ignore # mutmut generated
mutants_x__parse_agents__mutmut['x__parse_agents__mutmut_22'] = x__parse_agents__mutmut_22 # type: ignore # mutmut generated
mutants_x__parse_agents__mutmut['x__parse_agents__mutmut_23'] = x__parse_agents__mutmut_23 # type: ignore # mutmut generated
mutants_x__parse_agents__mutmut['x__parse_agents__mutmut_24'] = x__parse_agents__mutmut_24 # type: ignore # mutmut generated
mutants_x__parse_agents__mutmut['x__parse_agents__mutmut_25'] = x__parse_agents__mutmut_25 # type: ignore # mutmut generated
mutants_x__parse_agents__mutmut['x__parse_agents__mutmut_26'] = x__parse_agents__mutmut_26 # type: ignore # mutmut generated
mutants_x__parse_agents__mutmut['x__parse_agents__mutmut_27'] = x__parse_agents__mutmut_27 # type: ignore # mutmut generated
mutants_x__parse_agents__mutmut['x__parse_agents__mutmut_28'] = x__parse_agents__mutmut_28 # type: ignore # mutmut generated
mutants_x__parse_agents__mutmut['x__parse_agents__mutmut_29'] = x__parse_agents__mutmut_29 # type: ignore # mutmut generated
mutants_x__parse_agents__mutmut['x__parse_agents__mutmut_30'] = x__parse_agents__mutmut_30 # type: ignore # mutmut generated
mutants_x__parse_agents__mutmut['x__parse_agents__mutmut_31'] = x__parse_agents__mutmut_31 # type: ignore # mutmut generated
mutants_x__parse_agents__mutmut['x__parse_agents__mutmut_32'] = x__parse_agents__mutmut_32 # type: ignore # mutmut generated
mutants_x__parse_agents__mutmut['x__parse_agents__mutmut_33'] = x__parse_agents__mutmut_33 # type: ignore # mutmut generated
mutants_x__parse_agents__mutmut['x__parse_agents__mutmut_34'] = x__parse_agents__mutmut_34 # type: ignore # mutmut generated
mutants_x__parse_agents__mutmut['x__parse_agents__mutmut_35'] = x__parse_agents__mutmut_35 # type: ignore # mutmut generated
mutants_x__parse_agents__mutmut['x__parse_agents__mutmut_36'] = x__parse_agents__mutmut_36 # type: ignore # mutmut generated
mutants_x__parse_agents__mutmut['x__parse_agents__mutmut_37'] = x__parse_agents__mutmut_37 # type: ignore # mutmut generated
mutants_x__parse_agents__mutmut['x__parse_agents__mutmut_38'] = x__parse_agents__mutmut_38 # type: ignore # mutmut generated
mutants_x__parse_agents__mutmut['x__parse_agents__mutmut_39'] = x__parse_agents__mutmut_39 # type: ignore # mutmut generated
mutants_x__parse_agents__mutmut['x__parse_agents__mutmut_40'] = x__parse_agents__mutmut_40 # type: ignore # mutmut generated
mutants_x__parse_agents__mutmut['x__parse_agents__mutmut_41'] = x__parse_agents__mutmut_41 # type: ignore # mutmut generated
mutants_x__parse_agents__mutmut['x__parse_agents__mutmut_42'] = x__parse_agents__mutmut_42 # type: ignore # mutmut generated
mutants_x__parse_agents__mutmut['x__parse_agents__mutmut_43'] = x__parse_agents__mutmut_43 # type: ignore # mutmut generated
mutants_x__parse_agents__mutmut['x__parse_agents__mutmut_44'] = x__parse_agents__mutmut_44 # type: ignore # mutmut generated
mutants_x__parse_agents__mutmut['x__parse_agents__mutmut_45'] = x__parse_agents__mutmut_45 # type: ignore # mutmut generated
mutants_x__parse_agents__mutmut['x__parse_agents__mutmut_46'] = x__parse_agents__mutmut_46 # type: ignore # mutmut generated
mutants_x__parse_agents__mutmut['x__parse_agents__mutmut_47'] = x__parse_agents__mutmut_47 # type: ignore # mutmut generated
mutants_x__parse_agents__mutmut['x__parse_agents__mutmut_48'] = x__parse_agents__mutmut_48 # type: ignore # mutmut generated
mutants_x__parse_agents__mutmut['x__parse_agents__mutmut_49'] = x__parse_agents__mutmut_49 # type: ignore # mutmut generated
mutants_x__parse_agents__mutmut['x__parse_agents__mutmut_50'] = x__parse_agents__mutmut_50 # type: ignore # mutmut generated
mutants_x__parse_agents__mutmut['x__parse_agents__mutmut_51'] = x__parse_agents__mutmut_51 # type: ignore # mutmut generated
mutants_x__parse_roles__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x__parse_roles__mutmut)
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


def x__parse_roles__mutmut_orig(raw: object) -> dict[str, str]:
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


def x__parse_roles__mutmut_1(raw: object) -> dict[str, str]:
    if isinstance(raw, dict):
        raise ConfigError("[roles] must be a table")
    roles: dict[str, str] = {}
    for role, agent in cast("dict[str, object]", raw).items():
        if role not in DEFAULT_ROLES:
            raise ConfigError(f"unknown role in [roles]: {role}")
        if not isinstance(agent, str):
            raise ConfigError(f"role {role} must name an agent")
        roles[role] = agent
    return roles


def x__parse_roles__mutmut_2(raw: object) -> dict[str, str]:
    if not isinstance(raw, dict):
        raise ConfigError(None)
    roles: dict[str, str] = {}
    for role, agent in cast("dict[str, object]", raw).items():
        if role not in DEFAULT_ROLES:
            raise ConfigError(f"unknown role in [roles]: {role}")
        if not isinstance(agent, str):
            raise ConfigError(f"role {role} must name an agent")
        roles[role] = agent
    return roles


def x__parse_roles__mutmut_3(raw: object) -> dict[str, str]:
    if not isinstance(raw, dict):
        raise ConfigError("XX[roles] must be a tableXX")
    roles: dict[str, str] = {}
    for role, agent in cast("dict[str, object]", raw).items():
        if role not in DEFAULT_ROLES:
            raise ConfigError(f"unknown role in [roles]: {role}")
        if not isinstance(agent, str):
            raise ConfigError(f"role {role} must name an agent")
        roles[role] = agent
    return roles


def x__parse_roles__mutmut_4(raw: object) -> dict[str, str]:
    if not isinstance(raw, dict):
        raise ConfigError("[ROLES] MUST BE A TABLE")
    roles: dict[str, str] = {}
    for role, agent in cast("dict[str, object]", raw).items():
        if role not in DEFAULT_ROLES:
            raise ConfigError(f"unknown role in [roles]: {role}")
        if not isinstance(agent, str):
            raise ConfigError(f"role {role} must name an agent")
        roles[role] = agent
    return roles


def x__parse_roles__mutmut_5(raw: object) -> dict[str, str]:
    if not isinstance(raw, dict):
        raise ConfigError("[roles] must be a table")
    roles: dict[str, str] = None
    for role, agent in cast("dict[str, object]", raw).items():
        if role not in DEFAULT_ROLES:
            raise ConfigError(f"unknown role in [roles]: {role}")
        if not isinstance(agent, str):
            raise ConfigError(f"role {role} must name an agent")
        roles[role] = agent
    return roles


def x__parse_roles__mutmut_6(raw: object) -> dict[str, str]:
    if not isinstance(raw, dict):
        raise ConfigError("[roles] must be a table")
    roles: dict[str, str] = {}
    for role, agent in cast(None, raw).items():
        if role not in DEFAULT_ROLES:
            raise ConfigError(f"unknown role in [roles]: {role}")
        if not isinstance(agent, str):
            raise ConfigError(f"role {role} must name an agent")
        roles[role] = agent
    return roles


def x__parse_roles__mutmut_7(raw: object) -> dict[str, str]:
    if not isinstance(raw, dict):
        raise ConfigError("[roles] must be a table")
    roles: dict[str, str] = {}
    for role, agent in cast("dict[str, object]", None).items():
        if role not in DEFAULT_ROLES:
            raise ConfigError(f"unknown role in [roles]: {role}")
        if not isinstance(agent, str):
            raise ConfigError(f"role {role} must name an agent")
        roles[role] = agent
    return roles


def x__parse_roles__mutmut_8(raw: object) -> dict[str, str]:
    if not isinstance(raw, dict):
        raise ConfigError("[roles] must be a table")
    roles: dict[str, str] = {}
    for role, agent in cast(raw).items():
        if role not in DEFAULT_ROLES:
            raise ConfigError(f"unknown role in [roles]: {role}")
        if not isinstance(agent, str):
            raise ConfigError(f"role {role} must name an agent")
        roles[role] = agent
    return roles


def x__parse_roles__mutmut_9(raw: object) -> dict[str, str]:
    if not isinstance(raw, dict):
        raise ConfigError("[roles] must be a table")
    roles: dict[str, str] = {}
    for role, agent in cast("dict[str, object]", ).items():
        if role not in DEFAULT_ROLES:
            raise ConfigError(f"unknown role in [roles]: {role}")
        if not isinstance(agent, str):
            raise ConfigError(f"role {role} must name an agent")
        roles[role] = agent
    return roles


def x__parse_roles__mutmut_10(raw: object) -> dict[str, str]:
    if not isinstance(raw, dict):
        raise ConfigError("[roles] must be a table")
    roles: dict[str, str] = {}
    for role, agent in cast("XXdict[str, object]XX", raw).items():
        if role not in DEFAULT_ROLES:
            raise ConfigError(f"unknown role in [roles]: {role}")
        if not isinstance(agent, str):
            raise ConfigError(f"role {role} must name an agent")
        roles[role] = agent
    return roles


def x__parse_roles__mutmut_11(raw: object) -> dict[str, str]:
    if not isinstance(raw, dict):
        raise ConfigError("[roles] must be a table")
    roles: dict[str, str] = {}
    for role, agent in cast("DICT[STR, OBJECT]", raw).items():
        if role not in DEFAULT_ROLES:
            raise ConfigError(f"unknown role in [roles]: {role}")
        if not isinstance(agent, str):
            raise ConfigError(f"role {role} must name an agent")
        roles[role] = agent
    return roles


def x__parse_roles__mutmut_12(raw: object) -> dict[str, str]:
    if not isinstance(raw, dict):
        raise ConfigError("[roles] must be a table")
    roles: dict[str, str] = {}
    for role, agent in cast("dict[str, object]", raw).items():
        if role in DEFAULT_ROLES:
            raise ConfigError(f"unknown role in [roles]: {role}")
        if not isinstance(agent, str):
            raise ConfigError(f"role {role} must name an agent")
        roles[role] = agent
    return roles


def x__parse_roles__mutmut_13(raw: object) -> dict[str, str]:
    if not isinstance(raw, dict):
        raise ConfigError("[roles] must be a table")
    roles: dict[str, str] = {}
    for role, agent in cast("dict[str, object]", raw).items():
        if role not in DEFAULT_ROLES:
            raise ConfigError(None)
        if not isinstance(agent, str):
            raise ConfigError(f"role {role} must name an agent")
        roles[role] = agent
    return roles


def x__parse_roles__mutmut_14(raw: object) -> dict[str, str]:
    if not isinstance(raw, dict):
        raise ConfigError("[roles] must be a table")
    roles: dict[str, str] = {}
    for role, agent in cast("dict[str, object]", raw).items():
        if role not in DEFAULT_ROLES:
            raise ConfigError(f"unknown role in [roles]: {role}")
        if isinstance(agent, str):
            raise ConfigError(f"role {role} must name an agent")
        roles[role] = agent
    return roles


def x__parse_roles__mutmut_15(raw: object) -> dict[str, str]:
    if not isinstance(raw, dict):
        raise ConfigError("[roles] must be a table")
    roles: dict[str, str] = {}
    for role, agent in cast("dict[str, object]", raw).items():
        if role not in DEFAULT_ROLES:
            raise ConfigError(f"unknown role in [roles]: {role}")
        if not isinstance(agent, str):
            raise ConfigError(None)
        roles[role] = agent
    return roles


def x__parse_roles__mutmut_16(raw: object) -> dict[str, str]:
    if not isinstance(raw, dict):
        raise ConfigError("[roles] must be a table")
    roles: dict[str, str] = {}
    for role, agent in cast("dict[str, object]", raw).items():
        if role not in DEFAULT_ROLES:
            raise ConfigError(f"unknown role in [roles]: {role}")
        if not isinstance(agent, str):
            raise ConfigError(f"role {role} must name an agent")
        roles[role] = None
    return roles

mutants_x__parse_roles__mutmut['_mutmut_orig'] = x__parse_roles__mutmut_orig # type: ignore # mutmut generated
mutants_x__parse_roles__mutmut['x__parse_roles__mutmut_1'] = x__parse_roles__mutmut_1 # type: ignore # mutmut generated
mutants_x__parse_roles__mutmut['x__parse_roles__mutmut_2'] = x__parse_roles__mutmut_2 # type: ignore # mutmut generated
mutants_x__parse_roles__mutmut['x__parse_roles__mutmut_3'] = x__parse_roles__mutmut_3 # type: ignore # mutmut generated
mutants_x__parse_roles__mutmut['x__parse_roles__mutmut_4'] = x__parse_roles__mutmut_4 # type: ignore # mutmut generated
mutants_x__parse_roles__mutmut['x__parse_roles__mutmut_5'] = x__parse_roles__mutmut_5 # type: ignore # mutmut generated
mutants_x__parse_roles__mutmut['x__parse_roles__mutmut_6'] = x__parse_roles__mutmut_6 # type: ignore # mutmut generated
mutants_x__parse_roles__mutmut['x__parse_roles__mutmut_7'] = x__parse_roles__mutmut_7 # type: ignore # mutmut generated
mutants_x__parse_roles__mutmut['x__parse_roles__mutmut_8'] = x__parse_roles__mutmut_8 # type: ignore # mutmut generated
mutants_x__parse_roles__mutmut['x__parse_roles__mutmut_9'] = x__parse_roles__mutmut_9 # type: ignore # mutmut generated
mutants_x__parse_roles__mutmut['x__parse_roles__mutmut_10'] = x__parse_roles__mutmut_10 # type: ignore # mutmut generated
mutants_x__parse_roles__mutmut['x__parse_roles__mutmut_11'] = x__parse_roles__mutmut_11 # type: ignore # mutmut generated
mutants_x__parse_roles__mutmut['x__parse_roles__mutmut_12'] = x__parse_roles__mutmut_12 # type: ignore # mutmut generated
mutants_x__parse_roles__mutmut['x__parse_roles__mutmut_13'] = x__parse_roles__mutmut_13 # type: ignore # mutmut generated
mutants_x__parse_roles__mutmut['x__parse_roles__mutmut_14'] = x__parse_roles__mutmut_14 # type: ignore # mutmut generated
mutants_x__parse_roles__mutmut['x__parse_roles__mutmut_15'] = x__parse_roles__mutmut_15 # type: ignore # mutmut generated
mutants_x__parse_roles__mutmut['x__parse_roles__mutmut_16'] = x__parse_roles__mutmut_16 # type: ignore # mutmut generated
mutants_x__validate__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x__validate__mutmut)
def _validate(agents: dict[str, list[str]], roles: dict[str, str]) -> None:
    for role, agent in roles.items():
        if agent not in agents:
            raise ConfigError(f"role {role} uses unknown agent: {agent}")
    if roles["test_writer"] == roles["builder"]:
        raise ConfigError("test_writer and builder must be different agents")
    if roles["reviewer"] == roles["builder"]:
        raise ConfigError("reviewer and builder must be different agents")


def x__validate__mutmut_orig(agents: dict[str, list[str]], roles: dict[str, str]) -> None:
    for role, agent in roles.items():
        if agent not in agents:
            raise ConfigError(f"role {role} uses unknown agent: {agent}")
    if roles["test_writer"] == roles["builder"]:
        raise ConfigError("test_writer and builder must be different agents")
    if roles["reviewer"] == roles["builder"]:
        raise ConfigError("reviewer and builder must be different agents")


def x__validate__mutmut_1(agents: dict[str, list[str]], roles: dict[str, str]) -> None:
    for role, agent in roles.items():
        if agent in agents:
            raise ConfigError(f"role {role} uses unknown agent: {agent}")
    if roles["test_writer"] == roles["builder"]:
        raise ConfigError("test_writer and builder must be different agents")
    if roles["reviewer"] == roles["builder"]:
        raise ConfigError("reviewer and builder must be different agents")


def x__validate__mutmut_2(agents: dict[str, list[str]], roles: dict[str, str]) -> None:
    for role, agent in roles.items():
        if agent not in agents:
            raise ConfigError(None)
    if roles["test_writer"] == roles["builder"]:
        raise ConfigError("test_writer and builder must be different agents")
    if roles["reviewer"] == roles["builder"]:
        raise ConfigError("reviewer and builder must be different agents")


def x__validate__mutmut_3(agents: dict[str, list[str]], roles: dict[str, str]) -> None:
    for role, agent in roles.items():
        if agent not in agents:
            raise ConfigError(f"role {role} uses unknown agent: {agent}")
    if roles["XXtest_writerXX"] == roles["builder"]:
        raise ConfigError("test_writer and builder must be different agents")
    if roles["reviewer"] == roles["builder"]:
        raise ConfigError("reviewer and builder must be different agents")


def x__validate__mutmut_4(agents: dict[str, list[str]], roles: dict[str, str]) -> None:
    for role, agent in roles.items():
        if agent not in agents:
            raise ConfigError(f"role {role} uses unknown agent: {agent}")
    if roles["TEST_WRITER"] == roles["builder"]:
        raise ConfigError("test_writer and builder must be different agents")
    if roles["reviewer"] == roles["builder"]:
        raise ConfigError("reviewer and builder must be different agents")


def x__validate__mutmut_5(agents: dict[str, list[str]], roles: dict[str, str]) -> None:
    for role, agent in roles.items():
        if agent not in agents:
            raise ConfigError(f"role {role} uses unknown agent: {agent}")
    if roles["test_writer"] != roles["builder"]:
        raise ConfigError("test_writer and builder must be different agents")
    if roles["reviewer"] == roles["builder"]:
        raise ConfigError("reviewer and builder must be different agents")


def x__validate__mutmut_6(agents: dict[str, list[str]], roles: dict[str, str]) -> None:
    for role, agent in roles.items():
        if agent not in agents:
            raise ConfigError(f"role {role} uses unknown agent: {agent}")
    if roles["test_writer"] == roles["XXbuilderXX"]:
        raise ConfigError("test_writer and builder must be different agents")
    if roles["reviewer"] == roles["builder"]:
        raise ConfigError("reviewer and builder must be different agents")


def x__validate__mutmut_7(agents: dict[str, list[str]], roles: dict[str, str]) -> None:
    for role, agent in roles.items():
        if agent not in agents:
            raise ConfigError(f"role {role} uses unknown agent: {agent}")
    if roles["test_writer"] == roles["BUILDER"]:
        raise ConfigError("test_writer and builder must be different agents")
    if roles["reviewer"] == roles["builder"]:
        raise ConfigError("reviewer and builder must be different agents")


def x__validate__mutmut_8(agents: dict[str, list[str]], roles: dict[str, str]) -> None:
    for role, agent in roles.items():
        if agent not in agents:
            raise ConfigError(f"role {role} uses unknown agent: {agent}")
    if roles["test_writer"] == roles["builder"]:
        raise ConfigError(None)
    if roles["reviewer"] == roles["builder"]:
        raise ConfigError("reviewer and builder must be different agents")


def x__validate__mutmut_9(agents: dict[str, list[str]], roles: dict[str, str]) -> None:
    for role, agent in roles.items():
        if agent not in agents:
            raise ConfigError(f"role {role} uses unknown agent: {agent}")
    if roles["test_writer"] == roles["builder"]:
        raise ConfigError("XXtest_writer and builder must be different agentsXX")
    if roles["reviewer"] == roles["builder"]:
        raise ConfigError("reviewer and builder must be different agents")


def x__validate__mutmut_10(agents: dict[str, list[str]], roles: dict[str, str]) -> None:
    for role, agent in roles.items():
        if agent not in agents:
            raise ConfigError(f"role {role} uses unknown agent: {agent}")
    if roles["test_writer"] == roles["builder"]:
        raise ConfigError("TEST_WRITER AND BUILDER MUST BE DIFFERENT AGENTS")
    if roles["reviewer"] == roles["builder"]:
        raise ConfigError("reviewer and builder must be different agents")


def x__validate__mutmut_11(agents: dict[str, list[str]], roles: dict[str, str]) -> None:
    for role, agent in roles.items():
        if agent not in agents:
            raise ConfigError(f"role {role} uses unknown agent: {agent}")
    if roles["test_writer"] == roles["builder"]:
        raise ConfigError("test_writer and builder must be different agents")
    if roles["XXreviewerXX"] == roles["builder"]:
        raise ConfigError("reviewer and builder must be different agents")


def x__validate__mutmut_12(agents: dict[str, list[str]], roles: dict[str, str]) -> None:
    for role, agent in roles.items():
        if agent not in agents:
            raise ConfigError(f"role {role} uses unknown agent: {agent}")
    if roles["test_writer"] == roles["builder"]:
        raise ConfigError("test_writer and builder must be different agents")
    if roles["REVIEWER"] == roles["builder"]:
        raise ConfigError("reviewer and builder must be different agents")


def x__validate__mutmut_13(agents: dict[str, list[str]], roles: dict[str, str]) -> None:
    for role, agent in roles.items():
        if agent not in agents:
            raise ConfigError(f"role {role} uses unknown agent: {agent}")
    if roles["test_writer"] == roles["builder"]:
        raise ConfigError("test_writer and builder must be different agents")
    if roles["reviewer"] != roles["builder"]:
        raise ConfigError("reviewer and builder must be different agents")


def x__validate__mutmut_14(agents: dict[str, list[str]], roles: dict[str, str]) -> None:
    for role, agent in roles.items():
        if agent not in agents:
            raise ConfigError(f"role {role} uses unknown agent: {agent}")
    if roles["test_writer"] == roles["builder"]:
        raise ConfigError("test_writer and builder must be different agents")
    if roles["reviewer"] == roles["XXbuilderXX"]:
        raise ConfigError("reviewer and builder must be different agents")


def x__validate__mutmut_15(agents: dict[str, list[str]], roles: dict[str, str]) -> None:
    for role, agent in roles.items():
        if agent not in agents:
            raise ConfigError(f"role {role} uses unknown agent: {agent}")
    if roles["test_writer"] == roles["builder"]:
        raise ConfigError("test_writer and builder must be different agents")
    if roles["reviewer"] == roles["BUILDER"]:
        raise ConfigError("reviewer and builder must be different agents")


def x__validate__mutmut_16(agents: dict[str, list[str]], roles: dict[str, str]) -> None:
    for role, agent in roles.items():
        if agent not in agents:
            raise ConfigError(f"role {role} uses unknown agent: {agent}")
    if roles["test_writer"] == roles["builder"]:
        raise ConfigError("test_writer and builder must be different agents")
    if roles["reviewer"] == roles["builder"]:
        raise ConfigError(None)


def x__validate__mutmut_17(agents: dict[str, list[str]], roles: dict[str, str]) -> None:
    for role, agent in roles.items():
        if agent not in agents:
            raise ConfigError(f"role {role} uses unknown agent: {agent}")
    if roles["test_writer"] == roles["builder"]:
        raise ConfigError("test_writer and builder must be different agents")
    if roles["reviewer"] == roles["builder"]:
        raise ConfigError("XXreviewer and builder must be different agentsXX")


def x__validate__mutmut_18(agents: dict[str, list[str]], roles: dict[str, str]) -> None:
    for role, agent in roles.items():
        if agent not in agents:
            raise ConfigError(f"role {role} uses unknown agent: {agent}")
    if roles["test_writer"] == roles["builder"]:
        raise ConfigError("test_writer and builder must be different agents")
    if roles["reviewer"] == roles["builder"]:
        raise ConfigError("REVIEWER AND BUILDER MUST BE DIFFERENT AGENTS")

mutants_x__validate__mutmut['_mutmut_orig'] = x__validate__mutmut_orig # type: ignore # mutmut generated
mutants_x__validate__mutmut['x__validate__mutmut_1'] = x__validate__mutmut_1 # type: ignore # mutmut generated
mutants_x__validate__mutmut['x__validate__mutmut_2'] = x__validate__mutmut_2 # type: ignore # mutmut generated
mutants_x__validate__mutmut['x__validate__mutmut_3'] = x__validate__mutmut_3 # type: ignore # mutmut generated
mutants_x__validate__mutmut['x__validate__mutmut_4'] = x__validate__mutmut_4 # type: ignore # mutmut generated
mutants_x__validate__mutmut['x__validate__mutmut_5'] = x__validate__mutmut_5 # type: ignore # mutmut generated
mutants_x__validate__mutmut['x__validate__mutmut_6'] = x__validate__mutmut_6 # type: ignore # mutmut generated
mutants_x__validate__mutmut['x__validate__mutmut_7'] = x__validate__mutmut_7 # type: ignore # mutmut generated
mutants_x__validate__mutmut['x__validate__mutmut_8'] = x__validate__mutmut_8 # type: ignore # mutmut generated
mutants_x__validate__mutmut['x__validate__mutmut_9'] = x__validate__mutmut_9 # type: ignore # mutmut generated
mutants_x__validate__mutmut['x__validate__mutmut_10'] = x__validate__mutmut_10 # type: ignore # mutmut generated
mutants_x__validate__mutmut['x__validate__mutmut_11'] = x__validate__mutmut_11 # type: ignore # mutmut generated
mutants_x__validate__mutmut['x__validate__mutmut_12'] = x__validate__mutmut_12 # type: ignore # mutmut generated
mutants_x__validate__mutmut['x__validate__mutmut_13'] = x__validate__mutmut_13 # type: ignore # mutmut generated
mutants_x__validate__mutmut['x__validate__mutmut_14'] = x__validate__mutmut_14 # type: ignore # mutmut generated
mutants_x__validate__mutmut['x__validate__mutmut_15'] = x__validate__mutmut_15 # type: ignore # mutmut generated
mutants_x__validate__mutmut['x__validate__mutmut_16'] = x__validate__mutmut_16 # type: ignore # mutmut generated
mutants_x__validate__mutmut['x__validate__mutmut_17'] = x__validate__mutmut_17 # type: ignore # mutmut generated
mutants_x__validate__mutmut['x__validate__mutmut_18'] = x__validate__mutmut_18 # type: ignore # mutmut generated
mutants_x_load_config__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_load_config__mutmut)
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


def x_load_config__mutmut_orig(root: Path) -> Config:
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


def x_load_config__mutmut_1(root: Path) -> Config:
    agents = None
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


def x_load_config__mutmut_2(root: Path) -> Config:
    agents = {name: list(None) for name, cmd in DEFAULT_AGENTS.items()}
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


def x_load_config__mutmut_3(root: Path) -> Config:
    agents = {name: list(cmd) for name, cmd in DEFAULT_AGENTS.items()}
    roles = None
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


def x_load_config__mutmut_4(root: Path) -> Config:
    agents = {name: list(cmd) for name, cmd in DEFAULT_AGENTS.items()}
    roles = dict(None)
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


def x_load_config__mutmut_5(root: Path) -> Config:
    agents = {name: list(cmd) for name, cmd in DEFAULT_AGENTS.items()}
    roles = dict(DEFAULT_ROLES)
    path = None
    if path.exists():
        try:
            raw = tomllib.loads(path.read_text(encoding="utf-8"))
        except tomllib.TOMLDecodeError as exc:
            raise ConfigError(f"{CONFIG_FILE} is not valid TOML: {exc}") from exc
        agents.update(_parse_agents(raw.get("agents", {})))
        roles.update(_parse_roles(raw.get("roles", {})))
    _validate(agents, roles)
    return Config(agents=agents, roles=roles)


def x_load_config__mutmut_6(root: Path) -> Config:
    agents = {name: list(cmd) for name, cmd in DEFAULT_AGENTS.items()}
    roles = dict(DEFAULT_ROLES)
    path = root * CONFIG_FILE
    if path.exists():
        try:
            raw = tomllib.loads(path.read_text(encoding="utf-8"))
        except tomllib.TOMLDecodeError as exc:
            raise ConfigError(f"{CONFIG_FILE} is not valid TOML: {exc}") from exc
        agents.update(_parse_agents(raw.get("agents", {})))
        roles.update(_parse_roles(raw.get("roles", {})))
    _validate(agents, roles)
    return Config(agents=agents, roles=roles)


def x_load_config__mutmut_7(root: Path) -> Config:
    agents = {name: list(cmd) for name, cmd in DEFAULT_AGENTS.items()}
    roles = dict(DEFAULT_ROLES)
    path = root / CONFIG_FILE
    if path.exists():
        try:
            raw = None
        except tomllib.TOMLDecodeError as exc:
            raise ConfigError(f"{CONFIG_FILE} is not valid TOML: {exc}") from exc
        agents.update(_parse_agents(raw.get("agents", {})))
        roles.update(_parse_roles(raw.get("roles", {})))
    _validate(agents, roles)
    return Config(agents=agents, roles=roles)


def x_load_config__mutmut_8(root: Path) -> Config:
    agents = {name: list(cmd) for name, cmd in DEFAULT_AGENTS.items()}
    roles = dict(DEFAULT_ROLES)
    path = root / CONFIG_FILE
    if path.exists():
        try:
            raw = tomllib.loads(None)
        except tomllib.TOMLDecodeError as exc:
            raise ConfigError(f"{CONFIG_FILE} is not valid TOML: {exc}") from exc
        agents.update(_parse_agents(raw.get("agents", {})))
        roles.update(_parse_roles(raw.get("roles", {})))
    _validate(agents, roles)
    return Config(agents=agents, roles=roles)


def x_load_config__mutmut_9(root: Path) -> Config:
    agents = {name: list(cmd) for name, cmd in DEFAULT_AGENTS.items()}
    roles = dict(DEFAULT_ROLES)
    path = root / CONFIG_FILE
    if path.exists():
        try:
            raw = tomllib.loads(path.read_text(encoding=None))
        except tomllib.TOMLDecodeError as exc:
            raise ConfigError(f"{CONFIG_FILE} is not valid TOML: {exc}") from exc
        agents.update(_parse_agents(raw.get("agents", {})))
        roles.update(_parse_roles(raw.get("roles", {})))
    _validate(agents, roles)
    return Config(agents=agents, roles=roles)


def x_load_config__mutmut_10(root: Path) -> Config:
    agents = {name: list(cmd) for name, cmd in DEFAULT_AGENTS.items()}
    roles = dict(DEFAULT_ROLES)
    path = root / CONFIG_FILE
    if path.exists():
        try:
            raw = tomllib.loads(path.read_text(encoding="XXutf-8XX"))
        except tomllib.TOMLDecodeError as exc:
            raise ConfigError(f"{CONFIG_FILE} is not valid TOML: {exc}") from exc
        agents.update(_parse_agents(raw.get("agents", {})))
        roles.update(_parse_roles(raw.get("roles", {})))
    _validate(agents, roles)
    return Config(agents=agents, roles=roles)


def x_load_config__mutmut_11(root: Path) -> Config:
    agents = {name: list(cmd) for name, cmd in DEFAULT_AGENTS.items()}
    roles = dict(DEFAULT_ROLES)
    path = root / CONFIG_FILE
    if path.exists():
        try:
            raw = tomllib.loads(path.read_text(encoding="UTF-8"))
        except tomllib.TOMLDecodeError as exc:
            raise ConfigError(f"{CONFIG_FILE} is not valid TOML: {exc}") from exc
        agents.update(_parse_agents(raw.get("agents", {})))
        roles.update(_parse_roles(raw.get("roles", {})))
    _validate(agents, roles)
    return Config(agents=agents, roles=roles)


def x_load_config__mutmut_12(root: Path) -> Config:
    agents = {name: list(cmd) for name, cmd in DEFAULT_AGENTS.items()}
    roles = dict(DEFAULT_ROLES)
    path = root / CONFIG_FILE
    if path.exists():
        try:
            raw = tomllib.loads(path.read_text(encoding="utf-8"))
        except tomllib.TOMLDecodeError as exc:
            raise ConfigError(None) from exc
        agents.update(_parse_agents(raw.get("agents", {})))
        roles.update(_parse_roles(raw.get("roles", {})))
    _validate(agents, roles)
    return Config(agents=agents, roles=roles)


def x_load_config__mutmut_13(root: Path) -> Config:
    agents = {name: list(cmd) for name, cmd in DEFAULT_AGENTS.items()}
    roles = dict(DEFAULT_ROLES)
    path = root / CONFIG_FILE
    if path.exists():
        try:
            raw = tomllib.loads(path.read_text(encoding="utf-8"))
        except tomllib.TOMLDecodeError as exc:
            raise ConfigError(f"{CONFIG_FILE} is not valid TOML: {exc}") from exc
        agents.update(None)
        roles.update(_parse_roles(raw.get("roles", {})))
    _validate(agents, roles)
    return Config(agents=agents, roles=roles)


def x_load_config__mutmut_14(root: Path) -> Config:
    agents = {name: list(cmd) for name, cmd in DEFAULT_AGENTS.items()}
    roles = dict(DEFAULT_ROLES)
    path = root / CONFIG_FILE
    if path.exists():
        try:
            raw = tomllib.loads(path.read_text(encoding="utf-8"))
        except tomllib.TOMLDecodeError as exc:
            raise ConfigError(f"{CONFIG_FILE} is not valid TOML: {exc}") from exc
        agents.update(_parse_agents(None))
        roles.update(_parse_roles(raw.get("roles", {})))
    _validate(agents, roles)
    return Config(agents=agents, roles=roles)


def x_load_config__mutmut_15(root: Path) -> Config:
    agents = {name: list(cmd) for name, cmd in DEFAULT_AGENTS.items()}
    roles = dict(DEFAULT_ROLES)
    path = root / CONFIG_FILE
    if path.exists():
        try:
            raw = tomllib.loads(path.read_text(encoding="utf-8"))
        except tomllib.TOMLDecodeError as exc:
            raise ConfigError(f"{CONFIG_FILE} is not valid TOML: {exc}") from exc
        agents.update(_parse_agents(raw.get(None, {})))
        roles.update(_parse_roles(raw.get("roles", {})))
    _validate(agents, roles)
    return Config(agents=agents, roles=roles)


def x_load_config__mutmut_16(root: Path) -> Config:
    agents = {name: list(cmd) for name, cmd in DEFAULT_AGENTS.items()}
    roles = dict(DEFAULT_ROLES)
    path = root / CONFIG_FILE
    if path.exists():
        try:
            raw = tomllib.loads(path.read_text(encoding="utf-8"))
        except tomllib.TOMLDecodeError as exc:
            raise ConfigError(f"{CONFIG_FILE} is not valid TOML: {exc}") from exc
        agents.update(_parse_agents(raw.get("agents", None)))
        roles.update(_parse_roles(raw.get("roles", {})))
    _validate(agents, roles)
    return Config(agents=agents, roles=roles)


def x_load_config__mutmut_17(root: Path) -> Config:
    agents = {name: list(cmd) for name, cmd in DEFAULT_AGENTS.items()}
    roles = dict(DEFAULT_ROLES)
    path = root / CONFIG_FILE
    if path.exists():
        try:
            raw = tomllib.loads(path.read_text(encoding="utf-8"))
        except tomllib.TOMLDecodeError as exc:
            raise ConfigError(f"{CONFIG_FILE} is not valid TOML: {exc}") from exc
        agents.update(_parse_agents(raw.get({})))
        roles.update(_parse_roles(raw.get("roles", {})))
    _validate(agents, roles)
    return Config(agents=agents, roles=roles)


def x_load_config__mutmut_18(root: Path) -> Config:
    agents = {name: list(cmd) for name, cmd in DEFAULT_AGENTS.items()}
    roles = dict(DEFAULT_ROLES)
    path = root / CONFIG_FILE
    if path.exists():
        try:
            raw = tomllib.loads(path.read_text(encoding="utf-8"))
        except tomllib.TOMLDecodeError as exc:
            raise ConfigError(f"{CONFIG_FILE} is not valid TOML: {exc}") from exc
        agents.update(_parse_agents(raw.get("agents", )))
        roles.update(_parse_roles(raw.get("roles", {})))
    _validate(agents, roles)
    return Config(agents=agents, roles=roles)


def x_load_config__mutmut_19(root: Path) -> Config:
    agents = {name: list(cmd) for name, cmd in DEFAULT_AGENTS.items()}
    roles = dict(DEFAULT_ROLES)
    path = root / CONFIG_FILE
    if path.exists():
        try:
            raw = tomllib.loads(path.read_text(encoding="utf-8"))
        except tomllib.TOMLDecodeError as exc:
            raise ConfigError(f"{CONFIG_FILE} is not valid TOML: {exc}") from exc
        agents.update(_parse_agents(raw.get("XXagentsXX", {})))
        roles.update(_parse_roles(raw.get("roles", {})))
    _validate(agents, roles)
    return Config(agents=agents, roles=roles)


def x_load_config__mutmut_20(root: Path) -> Config:
    agents = {name: list(cmd) for name, cmd in DEFAULT_AGENTS.items()}
    roles = dict(DEFAULT_ROLES)
    path = root / CONFIG_FILE
    if path.exists():
        try:
            raw = tomllib.loads(path.read_text(encoding="utf-8"))
        except tomllib.TOMLDecodeError as exc:
            raise ConfigError(f"{CONFIG_FILE} is not valid TOML: {exc}") from exc
        agents.update(_parse_agents(raw.get("AGENTS", {})))
        roles.update(_parse_roles(raw.get("roles", {})))
    _validate(agents, roles)
    return Config(agents=agents, roles=roles)


def x_load_config__mutmut_21(root: Path) -> Config:
    agents = {name: list(cmd) for name, cmd in DEFAULT_AGENTS.items()}
    roles = dict(DEFAULT_ROLES)
    path = root / CONFIG_FILE
    if path.exists():
        try:
            raw = tomllib.loads(path.read_text(encoding="utf-8"))
        except tomllib.TOMLDecodeError as exc:
            raise ConfigError(f"{CONFIG_FILE} is not valid TOML: {exc}") from exc
        agents.update(_parse_agents(raw.get("agents", {})))
        roles.update(None)
    _validate(agents, roles)
    return Config(agents=agents, roles=roles)


def x_load_config__mutmut_22(root: Path) -> Config:
    agents = {name: list(cmd) for name, cmd in DEFAULT_AGENTS.items()}
    roles = dict(DEFAULT_ROLES)
    path = root / CONFIG_FILE
    if path.exists():
        try:
            raw = tomllib.loads(path.read_text(encoding="utf-8"))
        except tomllib.TOMLDecodeError as exc:
            raise ConfigError(f"{CONFIG_FILE} is not valid TOML: {exc}") from exc
        agents.update(_parse_agents(raw.get("agents", {})))
        roles.update(_parse_roles(None))
    _validate(agents, roles)
    return Config(agents=agents, roles=roles)


def x_load_config__mutmut_23(root: Path) -> Config:
    agents = {name: list(cmd) for name, cmd in DEFAULT_AGENTS.items()}
    roles = dict(DEFAULT_ROLES)
    path = root / CONFIG_FILE
    if path.exists():
        try:
            raw = tomllib.loads(path.read_text(encoding="utf-8"))
        except tomllib.TOMLDecodeError as exc:
            raise ConfigError(f"{CONFIG_FILE} is not valid TOML: {exc}") from exc
        agents.update(_parse_agents(raw.get("agents", {})))
        roles.update(_parse_roles(raw.get(None, {})))
    _validate(agents, roles)
    return Config(agents=agents, roles=roles)


def x_load_config__mutmut_24(root: Path) -> Config:
    agents = {name: list(cmd) for name, cmd in DEFAULT_AGENTS.items()}
    roles = dict(DEFAULT_ROLES)
    path = root / CONFIG_FILE
    if path.exists():
        try:
            raw = tomllib.loads(path.read_text(encoding="utf-8"))
        except tomllib.TOMLDecodeError as exc:
            raise ConfigError(f"{CONFIG_FILE} is not valid TOML: {exc}") from exc
        agents.update(_parse_agents(raw.get("agents", {})))
        roles.update(_parse_roles(raw.get("roles", None)))
    _validate(agents, roles)
    return Config(agents=agents, roles=roles)


def x_load_config__mutmut_25(root: Path) -> Config:
    agents = {name: list(cmd) for name, cmd in DEFAULT_AGENTS.items()}
    roles = dict(DEFAULT_ROLES)
    path = root / CONFIG_FILE
    if path.exists():
        try:
            raw = tomllib.loads(path.read_text(encoding="utf-8"))
        except tomllib.TOMLDecodeError as exc:
            raise ConfigError(f"{CONFIG_FILE} is not valid TOML: {exc}") from exc
        agents.update(_parse_agents(raw.get("agents", {})))
        roles.update(_parse_roles(raw.get({})))
    _validate(agents, roles)
    return Config(agents=agents, roles=roles)


def x_load_config__mutmut_26(root: Path) -> Config:
    agents = {name: list(cmd) for name, cmd in DEFAULT_AGENTS.items()}
    roles = dict(DEFAULT_ROLES)
    path = root / CONFIG_FILE
    if path.exists():
        try:
            raw = tomllib.loads(path.read_text(encoding="utf-8"))
        except tomllib.TOMLDecodeError as exc:
            raise ConfigError(f"{CONFIG_FILE} is not valid TOML: {exc}") from exc
        agents.update(_parse_agents(raw.get("agents", {})))
        roles.update(_parse_roles(raw.get("roles", )))
    _validate(agents, roles)
    return Config(agents=agents, roles=roles)


def x_load_config__mutmut_27(root: Path) -> Config:
    agents = {name: list(cmd) for name, cmd in DEFAULT_AGENTS.items()}
    roles = dict(DEFAULT_ROLES)
    path = root / CONFIG_FILE
    if path.exists():
        try:
            raw = tomllib.loads(path.read_text(encoding="utf-8"))
        except tomllib.TOMLDecodeError as exc:
            raise ConfigError(f"{CONFIG_FILE} is not valid TOML: {exc}") from exc
        agents.update(_parse_agents(raw.get("agents", {})))
        roles.update(_parse_roles(raw.get("XXrolesXX", {})))
    _validate(agents, roles)
    return Config(agents=agents, roles=roles)


def x_load_config__mutmut_28(root: Path) -> Config:
    agents = {name: list(cmd) for name, cmd in DEFAULT_AGENTS.items()}
    roles = dict(DEFAULT_ROLES)
    path = root / CONFIG_FILE
    if path.exists():
        try:
            raw = tomllib.loads(path.read_text(encoding="utf-8"))
        except tomllib.TOMLDecodeError as exc:
            raise ConfigError(f"{CONFIG_FILE} is not valid TOML: {exc}") from exc
        agents.update(_parse_agents(raw.get("agents", {})))
        roles.update(_parse_roles(raw.get("ROLES", {})))
    _validate(agents, roles)
    return Config(agents=agents, roles=roles)


def x_load_config__mutmut_29(root: Path) -> Config:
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
    _validate(None, roles)
    return Config(agents=agents, roles=roles)


def x_load_config__mutmut_30(root: Path) -> Config:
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
    _validate(agents, None)
    return Config(agents=agents, roles=roles)


def x_load_config__mutmut_31(root: Path) -> Config:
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
    _validate(roles)
    return Config(agents=agents, roles=roles)


def x_load_config__mutmut_32(root: Path) -> Config:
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
    _validate(agents, )
    return Config(agents=agents, roles=roles)


def x_load_config__mutmut_33(root: Path) -> Config:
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
    return Config(agents=None, roles=roles)


def x_load_config__mutmut_34(root: Path) -> Config:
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
    return Config(agents=agents, roles=None)


def x_load_config__mutmut_35(root: Path) -> Config:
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
    return Config(roles=roles)


def x_load_config__mutmut_36(root: Path) -> Config:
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
    return Config(agents=agents, )

mutants_x_load_config__mutmut['_mutmut_orig'] = x_load_config__mutmut_orig # type: ignore # mutmut generated
mutants_x_load_config__mutmut['x_load_config__mutmut_1'] = x_load_config__mutmut_1 # type: ignore # mutmut generated
mutants_x_load_config__mutmut['x_load_config__mutmut_2'] = x_load_config__mutmut_2 # type: ignore # mutmut generated
mutants_x_load_config__mutmut['x_load_config__mutmut_3'] = x_load_config__mutmut_3 # type: ignore # mutmut generated
mutants_x_load_config__mutmut['x_load_config__mutmut_4'] = x_load_config__mutmut_4 # type: ignore # mutmut generated
mutants_x_load_config__mutmut['x_load_config__mutmut_5'] = x_load_config__mutmut_5 # type: ignore # mutmut generated
mutants_x_load_config__mutmut['x_load_config__mutmut_6'] = x_load_config__mutmut_6 # type: ignore # mutmut generated
mutants_x_load_config__mutmut['x_load_config__mutmut_7'] = x_load_config__mutmut_7 # type: ignore # mutmut generated
mutants_x_load_config__mutmut['x_load_config__mutmut_8'] = x_load_config__mutmut_8 # type: ignore # mutmut generated
mutants_x_load_config__mutmut['x_load_config__mutmut_9'] = x_load_config__mutmut_9 # type: ignore # mutmut generated
mutants_x_load_config__mutmut['x_load_config__mutmut_10'] = x_load_config__mutmut_10 # type: ignore # mutmut generated
mutants_x_load_config__mutmut['x_load_config__mutmut_11'] = x_load_config__mutmut_11 # type: ignore # mutmut generated
mutants_x_load_config__mutmut['x_load_config__mutmut_12'] = x_load_config__mutmut_12 # type: ignore # mutmut generated
mutants_x_load_config__mutmut['x_load_config__mutmut_13'] = x_load_config__mutmut_13 # type: ignore # mutmut generated
mutants_x_load_config__mutmut['x_load_config__mutmut_14'] = x_load_config__mutmut_14 # type: ignore # mutmut generated
mutants_x_load_config__mutmut['x_load_config__mutmut_15'] = x_load_config__mutmut_15 # type: ignore # mutmut generated
mutants_x_load_config__mutmut['x_load_config__mutmut_16'] = x_load_config__mutmut_16 # type: ignore # mutmut generated
mutants_x_load_config__mutmut['x_load_config__mutmut_17'] = x_load_config__mutmut_17 # type: ignore # mutmut generated
mutants_x_load_config__mutmut['x_load_config__mutmut_18'] = x_load_config__mutmut_18 # type: ignore # mutmut generated
mutants_x_load_config__mutmut['x_load_config__mutmut_19'] = x_load_config__mutmut_19 # type: ignore # mutmut generated
mutants_x_load_config__mutmut['x_load_config__mutmut_20'] = x_load_config__mutmut_20 # type: ignore # mutmut generated
mutants_x_load_config__mutmut['x_load_config__mutmut_21'] = x_load_config__mutmut_21 # type: ignore # mutmut generated
mutants_x_load_config__mutmut['x_load_config__mutmut_22'] = x_load_config__mutmut_22 # type: ignore # mutmut generated
mutants_x_load_config__mutmut['x_load_config__mutmut_23'] = x_load_config__mutmut_23 # type: ignore # mutmut generated
mutants_x_load_config__mutmut['x_load_config__mutmut_24'] = x_load_config__mutmut_24 # type: ignore # mutmut generated
mutants_x_load_config__mutmut['x_load_config__mutmut_25'] = x_load_config__mutmut_25 # type: ignore # mutmut generated
mutants_x_load_config__mutmut['x_load_config__mutmut_26'] = x_load_config__mutmut_26 # type: ignore # mutmut generated
mutants_x_load_config__mutmut['x_load_config__mutmut_27'] = x_load_config__mutmut_27 # type: ignore # mutmut generated
mutants_x_load_config__mutmut['x_load_config__mutmut_28'] = x_load_config__mutmut_28 # type: ignore # mutmut generated
mutants_x_load_config__mutmut['x_load_config__mutmut_29'] = x_load_config__mutmut_29 # type: ignore # mutmut generated
mutants_x_load_config__mutmut['x_load_config__mutmut_30'] = x_load_config__mutmut_30 # type: ignore # mutmut generated
mutants_x_load_config__mutmut['x_load_config__mutmut_31'] = x_load_config__mutmut_31 # type: ignore # mutmut generated
mutants_x_load_config__mutmut['x_load_config__mutmut_32'] = x_load_config__mutmut_32 # type: ignore # mutmut generated
mutants_x_load_config__mutmut['x_load_config__mutmut_33'] = x_load_config__mutmut_33 # type: ignore # mutmut generated
mutants_x_load_config__mutmut['x_load_config__mutmut_34'] = x_load_config__mutmut_34 # type: ignore # mutmut generated
mutants_x_load_config__mutmut['x_load_config__mutmut_35'] = x_load_config__mutmut_35 # type: ignore # mutmut generated
mutants_x_load_config__mutmut['x_load_config__mutmut_36'] = x_load_config__mutmut_36 # type: ignore # mutmut generated
