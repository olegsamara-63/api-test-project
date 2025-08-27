import pytest
import requests

#@pytest.fixture(autouse=True)
#def disable_network_calls(monkeypatch):
#    """Фикстура для отключения реальных сетевых вызовов в тестах"""
#    def stunted_get():
#        raise RuntimeError("Network access not allowed during testing!")
    
#    monkeypatch.setattr(requests, "get", lambda *args, **kwargs: stunted_get())
#    monkeypatch.setattr(requests, "post", lambda *args, **kwargs: stunted_get())
#    monkeypatch.setattr(requests, "put", lambda *args, **kwargs: stunted_get())
#    monkeypatch.setattr(requests, "delete", lambda *args, **kwargs: stunted_get())