import main


def test_no_arguments_shows_gui_message_without_initializing_config(monkeypatch):
    shown = []
    initialized = []
    monkeypatch.setattr(main.sys, "argv", ["BBConverter.exe"])
    monkeypatch.setattr(main, "show_no_arguments_message", lambda: shown.append(True))
    monkeypatch.setattr(main, "ensure_config_dir", lambda: initialized.append(True))

    assert main.main() == 1
    assert shown == [True]
    assert initialized == []
