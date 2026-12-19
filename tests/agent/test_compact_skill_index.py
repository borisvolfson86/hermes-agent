"""Platform filtering and cache isolation for the optional compact index."""

from agent import prompt_builder as pb
from hermes_cli import config


def test_platform_opt_in(monkeypatch):
    cfg = {"skills": {}}
    monkeypatch.setattr(config, "load_config", lambda: cfg)
    assert not pb._compact_skill_index("telegram")
    cfg["skills"]["compact_index"] = ["telegram"]
    assert pb._compact_skill_index("telegram")
    assert not pb._compact_skill_index("cli")
    cfg["skills"]["compact_index"] = True
    assert pb._compact_skill_index(None)
