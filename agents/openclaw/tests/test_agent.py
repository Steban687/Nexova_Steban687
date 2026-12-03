"""
Unit tests for OpenClaw agent configuration and functionality.
"""

import pytest
from unittest.mock import Mock
from datetime import datetime, timezone
from agents.openclaw.agent import (
    OpenClawConfig,
    EmojiConfig,
    init_openclaw,
    generate_greeting_message,
    generate_ai_response,
    print_emoji_list,
    run_interactive_session,
    AGENT_NAME,
    AGENT_DISPLAY_NAME,
    AGENT_INTERNAL_NAME,
    GREETING,
    DEFAULT_EMOJI_CONFIG,
)


class TestEmojiConfig:
    """Test emoji configuration and retrieval."""

    def test_emoji_config_initialization(self):
        """Test that EmojiConfig initializes with all categories."""
        config = EmojiConfig()

        assert config.emotions is not None
        assert config.work is not None
        assert config.communication is not None
        assert config.time is not None
        assert config.status is not None
        assert config.categories is not None

    def test_emoji_config_counts(self):
        """Test that each category has expected emoji counts."""
        config = EmojiConfig()

        assert len(config.emotions) == 15
        assert len(config.work) == 15
        assert len(config.communication) == 15
        assert len(config.time) == 10
        assert len(config.status) == 11
        assert len(config.categories) == 10

    def test_get_all_emojis(self):
        """Test getting all emojis as flat dictionary."""
        config = EmojiConfig()
        all_emojis = config.get_all_emojis()

        # Total should be sum of all categories
        expected_total = 15 + 15 + 15 + 10 + 11 + 10
        assert len(all_emojis) == expected_total
        assert all_emojis["happy"] == "😊"
        assert all_emojis["rocket"] == "🚀"
        assert all_emojis["check"] == "✅"

    def test_get_emoji_by_category(self):
        """Test getting emojis organized by category."""
        config = EmojiConfig()
        by_category = config.get_emoji_by_category()

        assert "emotions" in by_category
        assert "work" in by_category
        assert "communication" in by_category
        assert "time" in by_category
        assert "status" in by_category
        assert "categories" in by_category

        assert by_category["emotions"]["happy"] == "😊"

    def test_get_emoji_success(self):
        """Test retrieving a specific emoji by name."""
        config = EmojiConfig()

        emoji = config.get_emoji("rocket")
        assert emoji == "🚀"

        emoji = config.get_emoji("HAPPY")  # Case insensitive
        assert emoji == "😊"

        emoji = config.get_emoji("smile")
        assert emoji == "😄"

    def test_get_emoji_not_found(self):
        """Test that non-existent emoji returns None."""
        config = EmojiConfig()

        emoji = config.get_emoji("nonexistent")
        assert emoji is None

    def test_list_emojis_formatted(self):
        """Test formatted emoji list generation."""
        config = EmojiConfig()
        formatted = config.list_emojis_formatted()

        # Should contain header
        assert "📋 **Emojis Disponibles en OpenClaw:**" in formatted

        # Should contain category headings
        assert "**Emotions:**" in formatted
        assert "**Work:**" in formatted
        assert "**Communication:**" in formatted

        # Should contain some emoji entries
        assert "`happy`" in formatted
        assert "😊" in formatted

    def test_emoji_names_are_unique(self):
        """Test that all emoji names are unique across categories."""
        config = EmojiConfig()
        all_emojis = config.get_all_emojis()

        # Number of unique names should equal total
        names = list(all_emojis.keys())
        assert len(names) == len(set(names))


class TestOpenClawConfig:
    """Test OpenClaw configuration."""

    def test_openclaw_config_initialization(self):
        """Test OpenClawConfig initializes with correct defaults."""
        config = OpenClawConfig()

        assert config.name == AGENT_INTERNAL_NAME
        assert config.display_name == AGENT_DISPLAY_NAME
        assert config.greeting == GREETING
        assert config.language == "es"
        assert config.version is not None
        assert isinstance(config.created_at, datetime)

    def test_openclaw_config_custom_values(self):
        """Test OpenClawConfig with custom values."""
        custom_greeting = "Hola desde OpenClaw"
        config = OpenClawConfig(
            name="CustomKai",
            greeting=custom_greeting,
            language="en",
        )

        assert config.name == "CustomKai"
        assert config.greeting == custom_greeting
        assert config.language == "en"
        assert config.display_name == AGENT_DISPLAY_NAME

    def test_openclaw_config_to_dict(self):
        """Test converting configuration to dictionary."""
        config = OpenClawConfig()
        config_dict = config.to_dict()

        assert config_dict["name"] == config.name
        assert config_dict["display_name"] == config.display_name
        assert config_dict["greeting"] == config.greeting
        assert config_dict["language"] == config.language
        assert config_dict["version"] == config.version
        assert "created_at" in config_dict
        assert isinstance(config_dict["created_at"], str)  # ISO format
        assert config_dict["total_emojis"] == 76
        assert len(config_dict["emoji_categories"]) == 6


class TestOpenClawInitialization:
    """Test agent initialization functions."""

    def test_init_openclaw_defaults(self):
        """Test initializing OpenClaw with default configuration."""
        openclaw = init_openclaw()

        assert openclaw.name == AGENT_INTERNAL_NAME
        assert openclaw.greeting == GREETING
        assert openclaw.language == "es"

    def test_init_openclaw_custom_name(self):
        """Test initializing OpenClaw with custom name."""
        openclaw = init_openclaw(name="CustomAssistant")

        assert openclaw.name == "CustomAssistant"
        assert openclaw.display_name == AGENT_DISPLAY_NAME

    def test_init_openclaw_custom_greeting(self):
        """Test initializing OpenClaw with custom greeting."""
        custom_greeting = "¡Hola! ¿En qué te puedo ayudar?"
        openclaw = init_openclaw(greeting=custom_greeting)

        assert openclaw.greeting == custom_greeting

    def test_init_openclaw_custom_language(self):
        """Test initializing OpenClaw with custom language."""
        openclaw = init_openclaw(language="en")

        assert openclaw.language == "en"


class TestGreetingGeneration:
    """Test greeting message generation."""

    def test_generate_greeting_simple(self):
        """Test generating simple greeting."""
        openclaw = init_openclaw()
        greeting = generate_greeting_message(openclaw)

        assert greeting == openclaw.greeting
        assert "Harbys" in greeting
        assert "pssss" in greeting

    def test_generate_greeting_with_emojis(self):
        """Test generating greeting with emoji list."""
        openclaw = init_openclaw()
        greeting = generate_greeting_message(openclaw, include_emojis=True)

        # Should contain original greeting
        assert openclaw.greeting in greeting

        # Should contain emoji reference
        assert "emoji" in greeting.lower()
        assert "😊" in greeting or "rocket" in greeting

    def test_generate_greeting_preserves_content(self):
        """Test that greeting generation preserves original content."""
        custom_greeting = "Mi saludo personalizado"
        openclaw = init_openclaw(greeting=custom_greeting)
        greeting = generate_greeting_message(openclaw)

        assert custom_greeting == greeting


class TestInteractiveSession:
    def test_interactive_session_processes_commands_until_exit(self, monkeypatch, capsys):
        messages = iter(["ayuda", "emojis", "salir"])
        monkeypatch.setattr("builtins.input", lambda _: next(messages))

        run_interactive_session(init_openclaw())

        output = capsys.readouterr().out
        assert "Comandos: ayuda, emojis, salir" in output
        assert "todavía no tengo conectado" not in output
        assert "Emojis Disponibles en OpenClaw" in output
        assert "¡Hasta luego!" in output

    def test_interactive_session_reports_missing_api_key(self, monkeypatch, capsys):
        messages = iter(["¿Qué servicios ofrece Nexova?", "salir"])
        monkeypatch.setattr("builtins.input", lambda _: next(messages))
        monkeypatch.delenv("OPENAI_API_KEY", raising=False)

        run_interactive_session(init_openclaw())

        output = capsys.readouterr().out
        assert "Verifica OPENAI_API_KEY" in output
        assert "¡Hasta luego!" in output


class TestAIResponse:
    def test_generate_ai_response_uses_client_and_keeps_context(self):
        client = Mock()
        client.chat.completions.create.return_value.choices = [
            Mock(message=Mock(content="Harbys responde"))
        ]
        history = []

        response = generate_ai_response(
            "Hola", history, init_openclaw(), client=client)

        assert response == "Harbys responde"
        assert history == [
            {"role": "user", "content": "Hola"},
            {"role": "assistant", "content": "Harbys responde"},
        ]
        request_messages = client.chat.completions.create.call_args.kwargs["messages"]
        assert request_messages[-1] == {"role": "user", "content": "Hola"}

    def test_generate_ai_response_requires_api_key(self, monkeypatch):
        monkeypatch.delenv("OPENAI_API_KEY", raising=False)

        with pytest.raises(ValueError, match="OPENAI_API_KEY"):
            generate_ai_response("Hola", [], init_openclaw())


class TestAgentConstants:
    """Test agent constants."""

    def test_agent_constants_exist(self):
        """Test that all agent constants are defined."""
        assert AGENT_NAME == "openclaw"
        assert AGENT_INTERNAL_NAME == "Kai"
        assert AGENT_DISPLAY_NAME == "Harbys"
        assert GREETING is not None
        assert len(GREETING) > 0

    def test_greeting_contains_key_elements(self):
        """Test that greeting contains expected elements."""
        assert "Harbys" in GREETING
        assert "pssss" in GREETING
        assert "ayudar" in GREETING


class TestEmojiConfigDefaults:
    """Test default emoji configuration."""

    def test_default_emoji_config_instance(self):
        """Test that DEFAULT_EMOJI_CONFIG is properly initialized."""
        assert DEFAULT_EMOJI_CONFIG is not None
        assert isinstance(DEFAULT_EMOJI_CONFIG, EmojiConfig)
        assert len(DEFAULT_EMOJI_CONFIG.get_all_emojis()) == 76

    def test_default_emoji_config_contains_common_emojis(self):
        """Test that default config contains common useful emojis."""
        emojis = DEFAULT_EMOJI_CONFIG.get_all_emojis()

        # Check for some essential emojis
        assert "happy" in emojis
        assert "rocket" in emojis
        assert "check" in emojis
        assert "error" in emojis
        assert "help" in emojis
        assert "target" in emojis


class TestIntegration:
    """Integration tests for complete workflows."""

    def test_full_agent_initialization_workflow(self):
        """Test complete agent initialization workflow."""
        # Initialize
        openclaw = init_openclaw()

        # Get greeting
        greeting = generate_greeting_message(openclaw)

        # Get emojis
        all_emojis = openclaw.emoji_config.get_all_emojis()
        rocket = openclaw.emoji_config.get_emoji("rocket")

        # Export config
        config_dict = openclaw.to_dict()

        # Verify all parts work together
        assert greeting is not None
        assert len(all_emojis) > 0
        assert rocket == "🚀"
        assert config_dict["total_emojis"] == len(all_emojis)

    def test_multiple_instances_independent(self):
        """Test that multiple OpenClaw instances are independent."""
        config1 = init_openclaw(name="Kai1")
        config2 = init_openclaw(name="Kai2")

        assert config1.name == "Kai1"
        assert config2.name == "Kai2"
        assert config1.created_at != config2.created_at or config1.name != config2.name

    def test_emoji_config_consistency(self):
        """Test that emoji configuration remains consistent."""
        # Get emojis twice
        config1 = EmojiConfig()
        emojis1 = config1.get_all_emojis()

        config2 = EmojiConfig()
        emojis2 = config2.get_all_emojis()

        # Should be identical
        assert emojis1 == emojis2
        assert len(emojis1) == len(emojis2)


class TestEmojiCategories:
    """Detailed tests for emoji categories."""

    @pytest.mark.parametrize("emoji_name,expected_emoji", [
        ("happy", "😊"),
        ("rocket", "🚀"),
        ("check", "✅"),
        ("error", "🚫"),
        ("laptop", "💻"),
        ("chat", "💬"),
    ])
    def test_specific_emojis(self, emoji_name, expected_emoji):
        """Test that specific emojis have correct values."""
        config = EmojiConfig()
        emoji = config.get_emoji(emoji_name)
        assert emoji == expected_emoji

    def test_all_emojis_are_strings(self):
        """Test that all emoji values are non-empty strings."""
        config = EmojiConfig()
        all_emojis = config.get_all_emojis()

        for name, emoji in all_emojis.items():
            assert isinstance(emoji, str)
            assert len(emoji) > 0


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
