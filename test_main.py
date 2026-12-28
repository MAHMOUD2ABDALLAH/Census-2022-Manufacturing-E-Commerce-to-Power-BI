import importlib

import requests


def test_import_does_not_fetch_data_or_create_output(tmp_path, monkeypatch):
    def unexpected_request(*args, **kwargs):
        raise AssertionError("Importing main must not make network requests")

    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr(requests, "get", unexpected_request)
    monkeypatch.setattr(
        "builtins.input",
        lambda *args, **kwargs: (_ for _ in ()).throw(
            AssertionError("Importing main must not prompt for an API key")
        ),
    )

    importlib.import_module("main")

    assert not (tmp_path / "output").exists()
