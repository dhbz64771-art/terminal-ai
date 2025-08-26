from terminal_nexus.utils.config_manager import ConfigManager
import os

def test_env_expansion(tmp_path, monkeypatch):
    p = tmp_path / 'cfg.yaml'
    p.write_text('ai:\n  api_key: "${FAKE_KEY:-default}"\n')
    monkeypatch.setenv('FAKE_KEY', 'XYZ')
    cfg = ConfigManager.load(str(p))
    assert cfg['ai']['api_key'] == 'XYZ'
