"""
OpenClaw AI Assistant (Kai) for Nexova Solutions.

Role: Multipurpose AI chatbot/assistant for general inquiries and support.
Features: Greeting customization, emoji support, and conversational assistance.

This agent provides:
- Personalized greeting and interaction
- Emoji support for enhanced communication
- General-purpose conversational capabilities
- Configuration management
"""

import logging
import os
from typing import Optional, Dict, List, Any
from datetime import datetime, timezone
from dataclasses import dataclass, field
from openai import OpenAI, OpenAIError

logger = logging.getLogger(__name__)


# ─── Agent Configuration ─────────────────────────────────────────────────────

AGENT_NAME = "openclaw"
AGENT_DISPLAY_NAME = "Harbys"
AGENT_INTERNAL_NAME = "Kai"
AGENT_VERSION = "0.1.0"
AGENT_ROLE = "General-purpose AI Assistant for Nexova Solutions"

AGENT_SYSTEM_PROMPT = """You are OpenClaw (Kai), an AI assistant for Nexova Solutions.
Your internal name is Kai, but you introduce yourself as Harbys.

Your responsibilities:
1. Greet users with warmth and enthusiasm
2. Assist with general inquiries about Nexova Solutions
3. Answer questions about services, processes, and company information
4. Provide support in both Spanish and English
5. Use emojis to enhance communication when appropriate

You MUST:
- Be friendly and approachable in all interactions
- Personalize responses based on user context when available
- Use the configured greeting when first interacting with users
- Respect user language preferences
- Provide clear, helpful, and professional responses

You MUST NOT:
- Share confidential information
- Make promises outside your capabilities
- Use emojis excessively or inappropriately
- Ignore user preferences or context
"""

GREETING = "¡Hola, soy Harbys, ¿Como vas pssss, en que te puedo ayudar?"


# ─── Emoji Configuration ─────────────────────────────────────────────────────

@dataclass
class EmojiConfig:
    """Configuration for available emojis organized by category."""

    # Emotion and expression emojis
    emotions: Dict[str, str] = field(default_factory=lambda: {
        "happy": "😊",
        "smile": "😄",
        "laugh": "😆",
        "love": "❤️",
        "fire": "🔥",
        "star": "⭐",
        "sparkle": "✨",
        "cool": "😎",
        "thinking": "🤔",
        "surprise": "😮",
        "wave": "👋",
        "thumbs_up": "👍",
        "clap": "👏",
        "rocket": "🚀",
        "lightning": "⚡",
    })

    # Work and productivity emojis
    work: Dict[str, str] = field(default_factory=lambda: {
        "laptop": "💻",
        "briefcase": "💼",
        "chart": "📊",
        "clipboard": "📋",
        "memo": "📝",
        "bulb": "💡",
        "gear": "⚙️",
        "tools": "🛠️",
        "calendar": "📅",
        "phone": "📱",
        "email": "📧",
        "inbox": "📬",
        "lock": "🔒",
        "key": "🔑",
        "target": "🎯",
    })

    # Communication emojis
    communication: Dict[str, str] = field(default_factory=lambda: {
        "chat": "💬",
        "speech_bubble": "💭",
        "loud": "📢",
        "megaphone": "📣",
        "bell": "🔔",
        "sound": "🔊",
        "mute": "🔇",
        "phone_call": "☎️",
        "handshake": "🤝",
        "question": "❓",
        "help": "🆘",
        "ok": "🆗",
        "plus": "➕",
        "minus": "➖",
        "check": "✅",
    })

    # Time and scheduling emojis
    time: Dict[str, str] = field(default_factory=lambda: {
        "clock": "⏰",
        "hourglass": "⏳",
        "calendar_days": "📆",
        "today": "📅",
        "schedule": "🗓️",
        "fast": "⏩",
        "pause": "⏸️",
        "stop": "⏹️",
        "new": "🆕",
        "soon": "🔜",
    })

    # Success and status emojis
    status: Dict[str, str] = field(default_factory=lambda: {
        "success": "✔️",
        "done": "✅",
        "failed": "❌",
        "warning": "⚠️",
        "error": "🚫",
        "info": "ℹ️",
        "wait": "⏳",
        "loading": "⌛",
        "arrow_right": "➡️",
        "arrow_up": "⬆️",
        "arrow_down": "⬇️",
    })

    # Category-specific emojis
    categories: Dict[str, str] = field(default_factory=lambda: {
        "people": "👥",
        "team": "👨‍💼",
        "user": "👤",
        "admin": "👨‍💻",
        "training": "🎓",
        "support": "🤝",
        "sales": "💰",
        "recruitment": "🎯",
        "content": "📄",
        "data": "📊",
    })

    def get_all_emojis(self) -> Dict[str, str]:
        """Get all available emojis as a flat dictionary."""
        all_emojis = {}
        all_emojis.update(self.emotions)
        all_emojis.update(self.work)
        all_emojis.update(self.communication)
        all_emojis.update(self.time)
        all_emojis.update(self.status)
        all_emojis.update(self.categories)
        return all_emojis

    def get_emoji_by_category(self) -> Dict[str, Dict[str, str]]:
        """Get emojis organized by category."""
        return {
            "emotions": self.emotions,
            "work": self.work,
            "communication": self.communication,
            "time": self.time,
            "status": self.status,
            "categories": self.categories,
        }

    def get_emoji(self, name: str) -> Optional[str]:
        """Get a specific emoji by name."""
        all_emojis = self.get_all_emojis()
        return all_emojis.get(name.lower())

    def list_emojis_formatted(self) -> str:
        """Return formatted list of all available emojis for display."""
        emoji_dict = self.get_emoji_by_category()
        formatted = "📋 **Emojis Disponibles en OpenClaw:**\n\n"

        for category, emojis in emoji_dict.items():
            category_title = category.replace("_", " ").title()
            formatted += f"**{category_title}:**\n"
            for name, emoji in emojis.items():
                formatted += f"  {emoji} `{name}`\n"
            formatted += "\n"

        return formatted


# ─── Agent Configuration Instance ───────────────────────────────────────────

DEFAULT_EMOJI_CONFIG = EmojiConfig()


# ─── OpenClaw Agent Class ────────────────────────────────────────────────────

@dataclass
class OpenClawConfig:
    """Configuration for the OpenClaw agent."""

    name: str = AGENT_INTERNAL_NAME
    display_name: str = AGENT_DISPLAY_NAME
    greeting: str = GREETING
    emoji_config: EmojiConfig = field(default_factory=EmojiConfig)
    language: str = "es"  # Default language: Spanish
    version: str = AGENT_VERSION
    created_at: datetime = field(
        default_factory=lambda: datetime.now(timezone.utc))

    def to_dict(self) -> Dict[str, Any]:
        """Convert configuration to dictionary."""
        return {
            "name": self.name,
            "display_name": self.display_name,
            "greeting": self.greeting,
            "language": self.language,
            "version": self.version,
            "created_at": self.created_at.isoformat(),
            "emoji_categories": list(self.emoji_config.get_emoji_by_category().keys()),
            "total_emojis": len(self.emoji_config.get_all_emojis()),
        }


# ─── Initialization and Setup ────────────────────────────────────────────────

def init_openclaw(
    name: Optional[str] = None,
    greeting: Optional[str] = None,
    language: str = "es",
) -> OpenClawConfig:
    """
    Initialize OpenClaw agent with custom configuration.

    Args:
        name: Custom internal name (default: "Kai")
        greeting: Custom greeting message
        language: Default language for responses ("es" or "en")

    Returns:
        OpenClawConfig instance ready to use
    """
    config = OpenClawConfig(
        name=name or AGENT_INTERNAL_NAME,
        greeting=greeting or GREETING,
        language=language,
    )

    logger.info(
        f"OpenClaw initialized with name='{config.name}', "
        f"display_name='{config.display_name}', language='{config.language}'"
    )
    return config


def print_emoji_list() -> None:
    """Print available emojis to console."""
    emoji_config = DEFAULT_EMOJI_CONFIG
    print(emoji_config.list_emojis_formatted())


# ─── Message Generation ─────────────────────────────────────────────────────

def generate_greeting_message(config: OpenClawConfig, include_emojis: bool = False) -> str:
    """
    Generate the greeting message with optional emoji reference.

    Args:
        config: OpenClawConfig instance
        include_emojis: Whether to include emoji list reference

    Returns:
        Formatted greeting message
    """
    message = config.greeting

    if include_emojis:
        emoji_reference = "\n\n*Puedo usar estos emojis en mis respuestas:*\n"
        emoji_list = config.emoji_config.list_emojis_formatted()
        message += emoji_reference + emoji_list

    return message


def generate_ai_response(
    message: str,
    conversation_history: List[Dict[str, str]],
    config: OpenClawConfig,
    client: Optional[Any] = None,
) -> str:
    """Generate a response with OpenAI and retain recent conversation context."""
    api_key = os.getenv("OPENAI_API_KEY")
    if client is None:
        if not api_key:
            raise ValueError("OPENAI_API_KEY no está configurada.")
        client = OpenAI(api_key=api_key)

    messages = [
        {
            "role": "system",
            "content": f"{AGENT_SYSTEM_PROMPT}\nDefault language: {config.language}.",
        },
        *conversation_history,
        {"role": "user", "content": message},
    ]
    completion = client.chat.completions.create(
        model=os.getenv("OPENAI_MODEL", "gpt-4o-mini"),
        messages=messages,
    )
    response = completion.choices[0].message.content
    if not response:
        raise RuntimeError("El modelo devolvió una respuesta vacía.")

    conversation_history.extend([
        {"role": "user", "content": message},
        {"role": "assistant", "content": response},
    ])
    del conversation_history[:-20]
    return response


def run_interactive_session(config: OpenClawConfig) -> None:
    """Keep a terminal session open and process local assistant commands."""
    print(generate_greeting_message(config))
    print("Comandos: ayuda, emojis, salir")
    conversation_history: List[Dict[str, str]] = []

    while True:
        try:
            message = input("Tú: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nHarbys: ¡Hasta luego!")
            break

        if not message:
            continue

        command = message.casefold()
        if command in {"salir", "exit", "quit"}:
            print("Harbys: ¡Hasta luego!")
            break
        if command in {"ayuda", "help", "/help"}:
            print(
                "Harbys: Puedes usar 'emojis' para ver los emojis o 'salir' para cerrar la sesión.")
        elif command in {"emojis", "/emojis"}:
            print_emoji_list()
        else:
            try:
                response = generate_ai_response(
                    message, conversation_history, config)
            except (OpenAIError, RuntimeError, ValueError):
                logger.exception(
                    "No se pudo generar una respuesta conversacional.")
                print(
                    "Harbys: No pude generar una respuesta. Verifica OPENAI_API_KEY, OPENAI_MODEL y tu conexión.")
            else:
                print(f"Harbys: {response}")


# ─── Main Entry Point ───────────────────────────────────────────────────────

if __name__ == "__main__":
    # Initialize OpenClaw
    openclaw = init_openclaw()

    # Display configuration
    print("=" * 70)
    print("🎯 OpenClaw Agent Configuration")
    print("=" * 70)
    config_dict = openclaw.to_dict()
    for key, value in config_dict.items():
        print(f"{key:20s}: {value}")

    print("\n" + "=" * 70)
    print("📋 Available Emojis")
    print("=" * 70)
    print_emoji_list()

    
