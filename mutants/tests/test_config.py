from __future__ import annotations

from pathlib import Path

import pytest

from astack.config import CONFIG_FILE, DEFAULT_ROLES, ConfigError, load_config


def write_config(root: Path, text: str) -> None:
    (root / CONFIG_FILE).write_text(text)


def test_defaults_without_config_file(tmp_path: Path) -> None:
    config = load_config(tmp_path)
    assert config.roles == DEFAULT_ROLES
    assert config.roles["test_writer"] != config.roles["builder"]
    name, command = config.command_for("builder")
    assert name == "claude"
    assert "{prompt}" in command


def test_role_override(tmp_path: Path) -> None:
    write_config(tmp_path, '[roles]\ntest_writer = "gemini"\n')
    assert load_config(tmp_path).roles["test_writer"] == "gemini"


def test_custom_agent(tmp_path: Path) -> None:
    write_config(
        tmp_path,
        '[agents.mine]\ncommand = ["mine", "run", "{prompt}"]\n[roles]\nreviewer = "mine"\n',
    )
    name, command = load_config(tmp_path).command_for("reviewer")
    assert (name, command) == ("mine", ["mine", "run", "{prompt}"])


@pytest.mark.parametrize(
    "text",
    [
        "not = [valid",
        '[roles]\nbuilder = "codex"\ntest_writer = "codex"\n',
        '[roles]\nreviewer = "claude"\n',
        '[roles]\nbuilder = "nobody"\n',
        '[roles]\nmanager = "claude"\n',
        "[roles]\nbuilder = 3\n",
        '[agents.x]\ncommand = ["x"]\n',
        '[agents.x]\ncommand = ["x", "{prompt}", "{prompt}"]\n',
        '[agents.x]\ncommand = ["x", "--msg={prompt}"]\n',
        "[agents.x]\ncommand = []\n",
        '[agents.x]\ncommand = ["x", 1, "{prompt}"]\n',
        'agents = "x"\n',
        '[agents]\nx = "y"\n',
        'roles = "x"\n',
    ],
)
def test_invalid_config_is_rejected(tmp_path: Path, text: str) -> None:
    write_config(tmp_path, text)
    with pytest.raises(ConfigError):
        load_config(tmp_path)


def test_unknown_role_lookup(tmp_path: Path) -> None:
    with pytest.raises(ConfigError):
        load_config(tmp_path).command_for("manager")
