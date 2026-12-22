import pytest
from test_greeting import TOKEN


def test_configuration_never_exposes_token_and_rejects_unsafe_origins():
    from sudeo_bot.config import ConfigurationError, Settings

    settings = Settings.load({"TELEGRAM_BOT_TOKEN": TOKEN})
    assert TOKEN not in repr(settings)
    assert settings.api_origin == "https://api.telegram.org"
    for env in (
        {},
        {"TELEGRAM_BOT_TOKEN": "private-malformed-value"},
        {"TELEGRAM_BOT_TOKEN": TOKEN, "SUDEO_BOT_API_ORIGIN": "http://127.0.0.1:1234"},
        {
            "TELEGRAM_BOT_TOKEN": TOKEN,
            "SUDEO_BOT_TEST_MODE": "true",
            "SUDEO_BOT_API_ORIGIN": "https://foreign.invalid",
        },
        {
            "TELEGRAM_BOT_TOKEN": "987654321:REAL_LOOKING_BUT_SYNTHETIC_abcdefgh",
            "SUDEO_BOT_TEST_MODE": "true",
            "SUDEO_BOT_API_ORIGIN": "http://127.0.0.1:1234",
        },
    ):
        with pytest.raises(ConfigurationError) as error:
            Settings.load(env)
        assert str(error.value) == "Invalid bot configuration"
        assert "private-malformed-value" not in str(error.value)
    fixture = Settings.load(
        {
            "TELEGRAM_BOT_TOKEN": TOKEN,
            "SUDEO_BOT_TEST_MODE": "true",
            "SUDEO_BOT_API_ORIGIN": "http://127.0.0.1:1234",
        }
    )
    assert fixture.api_origin == "http://127.0.0.1:1234"
