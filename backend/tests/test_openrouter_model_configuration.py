import asyncio

import pytest

from backend.app.core.config import settings
from backend.app.services import openrouter


def test_openrouter_model_list_omits_blank_entries(monkeypatch):
    monkeypatch.setattr(settings, "openrouter_model", " ")
    monkeypatch.setattr(settings, "openrouter_fallback_models", " , test/fallback, , test/second ")

    assert openrouter.get_openrouter_models() == ["test/fallback", "test/second"]


def test_recipe_generation_fails_clearly_when_no_models_are_configured(monkeypatch):
    monkeypatch.setattr(settings, "openrouter_api_key", "test-key")
    monkeypatch.setattr(settings, "openrouter_model", "")
    monkeypatch.setattr(settings, "openrouter_fallback_models", "")

    with pytest.raises(openrouter.OpenRouterError, match="No OpenRouter models are configured"):
        asyncio.run(openrouter.generate_recipe_with_model("Make tomato soup"))
