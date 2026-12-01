# OpenClaw Agent (Kai / Harbys)

**Version**: 0.1.0
**Internal Name**: Kai
**Display Name**: Harbys
**Language**: Spanish (ES) & English (EN)

---

## Overview

**OpenClaw** is a multipurpose AI assistant chatbot for Nexova Solutions. Known internally as **Kai**, the agent introduces itself as **Harbys** to users.

The agent provides:
- ✨ Personalized greeting and conversational interaction
- 🎨 Emoji support with configurable library for enhanced communication
- 💬 Multilingual assistance (Spanish and English)
- 🎯 General-purpose support for inquiries and guidance

---

## Features

### 1. **Personalized Greeting**
```
¡Hola, soy Harbys, ¿Como vas pssss, en que te puedo ayudar?
```

### 2. **Rich Emoji Library**

OpenClaw includes a comprehensive emoji configuration organized by category:

#### 📌 Available Emoji Categories:

| Category | Count | Examples |
|----------|-------|----------|
| **Emotions** | 15 | 😊 😄 ❤️ 🔥 ⭐ ✨ |
| **Work** | 15 | 💻 💼 📊 📋 💡 🛠️ |
| **Communication** | 15 | 💬 📢 🔔 🤝 ✅ |
| **Time & Scheduling** | 10 | ⏰ ⏳ 📅 🗓️ |
| **Status** | 11 | ✔️ ✅ ❌ ⚠️ ℹ️ |
| **Categories** | 10 | 👥 🎓 🤝 💰 🎯 |

**Total**: 76 available emojis ready to use

### 3. **Configuration**

The agent is configured through the `OpenClawConfig` dataclass:

```python
config = OpenClawConfig(
    name="Kai",                  # Internal identifier
    display_name="Harbys",       # Public-facing name
    greeting="¡Hola, soy Harbys...",
    language="es",               # Spanish by default
    version="0.1.0"
)
```

---

## Usage

### Initialize the Agent

```python
from agents.openclaw.agent import init_openclaw, generate_greeting_message

# Create configuration with defaults
openclaw = init_openclaw()

# Or customize
openclaw = init_openclaw(
    name="Kai",
    greeting="¡Hola, soy Harbys, ¿Como vas pssss, en que te puedo ayudar?",
    language="es"
)
```

### Display Available Emojis

```python
from agents.openclaw.agent import print_emoji_list

# Print formatted emoji list
print_emoji_list()

# Output:
# 📋 **Emojis Disponibles en OpenClaw:**
#
# **Emotions:**
#   😊 `happy`
#   😄 `smile`
#   ...
```

### Generate Greeting

```python
from agents.openclaw.agent import generate_greeting_message

# Simple greeting
greeting = generate_greeting_message(openclaw)

# With emoji reference
greeting_with_emojis = generate_greeting_message(openclaw, include_emojis=True)
```

### Get Specific Emoji

```python
emoji_config = openclaw.emoji_config

# Get single emoji
rocket = emoji_config.get_emoji("rocket")  # Returns: 🚀

# Get all emojis
all_emojis = emoji_config.get_all_emojis()

# Get emojis by category
by_category = emoji_config.get_emoji_by_category()
emotions = by_category["emotions"]
```

---

## Configuration Export

Convert configuration to dictionary format:

```python
config_dict = openclaw.to_dict()
# Returns:
# {
#     "name": "Kai",
#     "display_name": "Harbys",
#     "greeting": "¡Hola, soy Harbys...",
#     "language": "es",
#     "version": "0.1.0",
#     "created_at": "2024-12-01T...",
#     "emoji_categories": ["emotions", "work", "communication", ...],
#     "total_emojis": 76
# }
```

---

## Run as Standalone

Execute the agent module directly to see the configuration and emoji list:

```bash
python agents/openclaw/agent.py
```

Output:
```
======================================================================
🎯 OpenClaw Agent Configuration
======================================================================
name                : Kai
display_name        : Harbys
greeting            : ¡Hola, soy Harbys, ¿Como vas pssss, en que te puedo ayudar?
language            : es
version             : 0.1.0
...

======================================================================
📋 Available Emojis
======================================================================
📋 **Emojis Disponibles en OpenClaw:**

**Emotions:**
  😊 `happy`
  😄 `smile`
...

======================================================================
👋 Greeting Message
======================================================================
¡Hola, soy Harbys, ¿Como vas pssss, en que te puedo ayudar?
```

---

## Emoji Reference Guide

### Emotions (感情 / Emociones)
- 😊 `happy` — Happy, content
- 😄 `smile` — Smiling face
- 😆 `laugh` — Laughing out loud
- ❤️ `love` — Love, heart
- 🔥 `fire` — Exciting, hot
- ⭐ `star` — Star, excellence
- ✨ `sparkle` — Sparkle, magic
- 😎 `cool` — Cool, confident
- 🤔 `thinking` — Thinking, pondering
- 😮 `surprise` — Surprised
- 👋 `wave` — Wave, greeting
- 👍 `thumbs_up` — Approval
- 👏 `clap` — Applause
- 🚀 `rocket` — Launch, momentum
- ⚡ `lightning` — Energy, speed

### Work & Productivity (仕事 / Trabajo)
- 💻 `laptop` — Computer
- 💼 `briefcase` — Business
- 📊 `chart` — Analytics, data
- 📋 `clipboard` — Task list
- 📝 `memo` — Notes, documentation
- 💡 `bulb` — Idea
- ⚙️ `gear` — Settings, configuration
- 🛠️ `tools` — Tools, maintenance
- 📅 `calendar` — Planning, scheduling
- 📱 `phone` — Mobile, communication
- 📧 `email` — Email, messaging
- 📬 `inbox` — Inbox
- 🔒 `lock` — Security
- 🔑 `key` — Access, password
- 🎯 `target` — Goal, objective

### Communication (コミュニケーション / Comunicación)
- 💬 `chat` — Chat, conversation
- 💭 `speech_bubble` — Thinking, dialogue
- 📢 `loud` — Announcement
- 📣 `megaphone` — Broadcast
- 🔔 `bell` — Notification
- 🔊 `sound` — Sound, volume
- 🔇 `mute` — Mute, silence
- ☎️ `phone_call` — Phone
- 🤝 `handshake` — Agreement, partnership
- ❓ `question` — Question
- 🆘 `help` — Help, emergency
- 🆗 `ok` — Okay, approval
- ➕ `plus` — Add, increase
- ➖ `minus` — Remove, decrease
- ✅ `check` — Confirmed, done

### Time & Scheduling (時間 / Tiempo)
- ⏰ `clock` — Clock, alarm
- ⏳ `hourglass` — Time, waiting
- 📆 `calendar_days` — Calendar
- 📅 `today` — Today
- 🗓️ `schedule` — Schedule
- ⏩ `fast` — Fast forward
- ⏸️ `pause` — Pause
- ⏹️ `stop` — Stop
- 🆕 `new` — New
- 🔜 `soon` — Coming soon

### Status & Response (ステータス / Estado)
- ✔️ `success` — Success
- ✅ `done` — Completed
- ❌ `failed` — Failed
- ⚠️ `warning` — Warning
- 🚫 `error` — Error
- ℹ️ `info` — Information
- ⏳ `wait` — Wait, loading
- ⌛ `loading` — Loading
- ➡️ `arrow_right` — Next, continue
- ⬆️ `arrow_up` — Up, increase
- ⬇️ `arrow_down` — Down, decrease

### Categories (カテゴリー / Categorías)
- 👥 `people` — Team, group
- 👨‍💼 `team` — Professional team
- 👤 `user` — Single user
- 👨‍💻 `admin` — Administrator
- 🎓 `training` — Training, education
- 🤝 `support` — Support
- 💰 `sales` — Sales, revenue
- 🎯 `recruitment` — Recruitment
- 📄 `content` — Content, documents
- 📊 `data` — Data analytics

---

## Directory Structure

```
agents/openclaw/
├── agent.py                  # Main agent configuration and logic
├── README.md                 # This file (English)
├── README.es.md              # Spanish documentation
└── tests/
    ├── test_agent.py         # Unit tests
    └── README.md             # Test documentation
```

---

## Testing

Run tests to verify agent configuration:

```bash
pytest agents/openclaw/tests/test_agent.py -v
```

---

## Integration Examples

### With Flask Web Application

```python
from flask import Flask, jsonify
from agents.openclaw.agent import init_openclaw

app = Flask(__name__)
openclaw = init_openclaw()

@app.route("/api/greeting", methods=["GET"])
def greeting():
    return jsonify({
        "message": openclaw.greeting,
        "agent": openclaw.display_name,
        "emojis_available": len(openclaw.emoji_config.get_all_emojis())
    })
```

### With Chat System

```python
from agents.openclaw.agent import init_openclaw, generate_greeting_message

openclaw = init_openclaw()

# Initial chat setup
greeting = generate_greeting_message(openclaw)
print(greeting)

# In response (example)
user_query = "What emojis can you use?"
emoji_list = openclaw.emoji_config.list_emojis_formatted()
response = f"{emoji_list}"
print(response)
```

---

## Customization

### Add New Emojis

Extend the `EmojiConfig` class to add custom emojis:

```python
from agents.openclaw.agent import EmojiConfig

class CustomEmojiConfig(EmojiConfig):
    def __init__(self):
        super().__init__()
        self.emotions["custom"] = "🎪"
        self.work["custom_work"] = "🏭"
```

### Change Greeting

```python
from agents.openclaw.agent import init_openclaw

openclaw = init_openclaw(
    greeting="¡Hola! Soy Kai, tu asistente personal. ¿En qué puedo ayudarte?"
)
```

### Change Language

```python
from agents.openclaw.agent import init_openclaw

openclaw = init_openclaw(language="en")
```

---

## Related Agents

- [Selection Communication Agent](/agents/selection/) — Email automation for recruitment
- [Support Agent](/agents/support/) — Customer support automation

---

## Support & Issues

For issues, feature requests, or contributions:
1. Check existing tests in `tests/`
2. Update tests when modifying agent behavior
3. Document any new features in this README

---

**Last Updated**: 2024-12-01
**Maintainer**: Nexova AI Engineering Team
