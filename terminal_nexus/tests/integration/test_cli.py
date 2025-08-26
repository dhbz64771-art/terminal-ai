from terminal_nexus.nexus import main

def test_cli_no_shell(capsys, tmp_path, monkeypatch):
    cfg = tmp_path / 'cfg.yaml'
    cfg.write_text('ai:\n  api_key: "dummy"\n')
    main(["--config", str(cfg)])
    out = capsys.readouterr().out
    assert "Terminal Nexus initialized" in out
