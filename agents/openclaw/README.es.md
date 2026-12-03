# Agente OpenClaw (Kai / Harbys)

**Versión**: 0.1.0
**Nombre Interno**: Kai
**Nombre de Presentación**: Harbys
**Idioma**: Español (ES) e Inglés (EN)

---

## Resumen

**OpenClaw** es un asistente chatbot de IA multiusos para Nexova Solutions. Conocido internamente como **Kai**, el agente se presenta como **Harbys** a los usuarios.

El agente proporciona:

- ✨ Saludo personalizado e interacción conversacional
- 🎨 Soporte de emojis con librería configurable para comunicación mejorada
- 💬 Asistencia multilingüe (Español e Inglés)
- 🎯 Soporte de propósito general para consultas y orientación

---

## Características

### 1. **Saludo Personalizado**

```
¡Hola, soy Harbys, ¿Como vas pssss, en que te puedo ayudar?
```

### 2. **Librería Rica de Emojis**

OpenClaw incluye una configuración exhaustiva de emojis organizados por categoría:

#### 📌 Categorías de Emojis Disponibles:

| Categoría             | Cantidad | Ejemplos          |
| --------------------- | -------- | ----------------- |
| **Emociones**         | 15       | 😊 😄 ❤️ 🔥 ⭐ ✨ |
| **Trabajo**           | 15       | 💻 💼 📊 📋 💡 🛠️ |
| **Comunicación**      | 15       | 💬 📢 🔔 🤝 ✅    |
| **Tiempo y Horarios** | 10       | ⏰ ⏳ 📅 🗓️       |
| **Estado**            | 11       | ✔️ ✅ ❌ ⚠️ ℹ️    |
| **Categorías**        | 10       | 👥 🎓 🤝 💰 🎯    |

**Total**: 76 emojis disponibles listos para usar

### 3. **Configuración**

El agente se configura a través de la clase dataclass `OpenClawConfig`:

```python
config = OpenClawConfig(
    name="Kai",                  # Identificador interno
    display_name="Harbys",       # Nombre público
    greeting="¡Hola, soy Harbys...",
    language="es",               # Español por defecto
    version="0.1.0"
)
```

---

## Uso

### Inicializar el Agente

```python
from agents.openclaw.agent import init_openclaw, generate_greeting_message

# Crear configuración con valores por defecto
openclaw = init_openclaw()

# O personalizar
openclaw = init_openclaw(
    name="Kai",
    greeting="¡Hola, soy Harbys, ¿Como vas pssss, en que te puedo ayudar?",
    language="es"
)
```

### Mostrar Emojis Disponibles

```python
from agents.openclaw.agent import print_emoji_list

# Imprimir lista de emojis formateada
print_emoji_list()

# Salida:
# 📋 **Emojis Disponibles en OpenClaw:**
#
# **Emociones:**
#   😊 `happy`
#   😄 `smile`
#   ...
```

### Generar Saludo

```python
from agents.openclaw.agent import generate_greeting_message

# Saludo simple
greeting = generate_greeting_message(openclaw)

# Con referencia de emojis
greeting_with_emojis = generate_greeting_message(openclaw, include_emojis=True)
```

### Obtener Emoji Específico

```python
emoji_config = openclaw.emoji_config

# Obtener un emoji
rocket = emoji_config.get_emoji("rocket")  # Retorna: 🚀

# Obtener todos los emojis
all_emojis = emoji_config.get_all_emojis()

# Obtener emojis por categoría
by_category = emoji_config.get_emoji_by_category()
emotions = by_category["emotions"]
```

---

## Exportar Configuración

Convertir configuración a formato diccionario:

```python
config_dict = openclaw.to_dict()
# Retorna:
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

## Ejecutar de Forma Independiente

Ejecuta el módulo del agente directamente para ver la configuración y lista de emojis e iniciar una sesión interactiva:

```bash
python agents/openclaw/agent.py
```

En la sesión puedes usar `ayuda`, `emojis` y `salir` (también `exit` o `quit`). Los mensajes generales se envían a OpenAI, con el contexto reciente de la conversación.

Configura `OPENAI_API_KEY` en el entorno antes de iniciar el agente. Opcionalmente, define `OPENAI_MODEL` (por defecto `gpt-4o-mini`). No guardes la clave en el código ni la compartas en el chat.

Salida:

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

**Emociones:**
  😊 `happy`
  😄 `smile`
...

======================================================================
👋 Greeting Message
======================================================================
¡Hola, soy Harbys, ¿Como vas pssss, en que te puedo ayudar?
```

---

## Guía de Referencia de Emojis

### Emociones

- 😊 `happy` — Feliz, contento
- 😄 `smile` — Cara sonriente
- 😆 `laugh` — Riendo a carcajadas
- ❤️ `love` — Amor, corazón
- 🔥 `fire` — Emocionante, caliente
- ⭐ `star` — Estrella, excelencia
- ✨ `sparkle` — Brillo, magia
- 😎 `cool` — Genial, confiado
- 🤔 `thinking` — Pensando, reflexionando
- 😮 `surprise` — Sorprendido
- 👋 `wave` — Saludar, ondear
- 👍 `thumbs_up` — Aprobación
- 👏 `clap` — Aplauso
- 🚀 `rocket` — Lanzamiento, impulso
- ⚡ `lightning` — Energía, velocidad

### Trabajo y Productividad

- 💻 `laptop` — Computadora
- 💼 `briefcase` — Negocio
- 📊 `chart` — Análisis, datos
- 📋 `clipboard` — Lista de tareas
- 📝 `memo` — Notas, documentación
- 💡 `bulb` — Idea
- ⚙️ `gear` — Configuración
- 🛠️ `tools` — Herramientas, mantenimiento
- 📅 `calendar` — Planificación, horarios
- 📱 `phone` — Móvil, comunicación
- 📧 `email` — Correo, mensajería
- 📬 `inbox` — Bandeja de entrada
- 🔒 `lock` — Seguridad
- 🔑 `key` — Acceso, contraseña
- 🎯 `target` — Objetivo, meta

### Comunicación

- 💬 `chat` — Chat, conversación
- 💭 `speech_bubble` — Pensamiento, diálogo
- 📢 `loud` — Anuncio
- 📣 `megaphone` — Transmisión
- 🔔 `bell` — Notificación
- 🔊 `sound` — Sonido, volumen
- 🔇 `mute` — Silenciar
- ☎️ `phone_call` — Teléfono
- 🤝 `handshake` — Acuerdo, asociación
- ❓ `question` — Pregunta
- 🆘 `help` — Ayuda, emergencia
- 🆗 `ok` — Okay, aprobación
- ➕ `plus` — Añadir, aumentar
- ➖ `minus` — Eliminar, disminuir
- ✅ `check` — Confirmado, hecho

### Tiempo y Horarios

- ⏰ `clock` — Reloj, alarma
- ⏳ `hourglass` — Tiempo, esperando
- 📆 `calendar_days` — Calendario
- 📅 `today` — Hoy
- 🗓️ `schedule` — Horario
- ⏩ `fast` — Avance rápido
- ⏸️ `pause` — Pausa
- ⏹️ `stop` — Detener
- 🆕 `new` — Nuevo
- 🔜 `soon` — Próximamente

### Estado y Respuesta

- ✔️ `success` — Éxito
- ✅ `done` — Completado
- ❌ `failed` — Fallido
- ⚠️ `warning` — Advertencia
- 🚫 `error` — Error
- ℹ️ `info` — Información
- ⏳ `wait` — Esperar, cargando
- ⌛ `loading` — Cargando
- ➡️ `arrow_right` — Siguiente, continuar
- ⬆️ `arrow_up` — Arriba, aumentar
- ⬇️ `arrow_down` — Abajo, disminuir

### Categorías

- 👥 `people` — Equipo, grupo
- 👨‍💼 `team` — Equipo profesional
- 👤 `user` — Usuario individual
- 👨‍💻 `admin` — Administrador
- 🎓 `training` — Formación, educación
- 🤝 `support` — Soporte
- 💰 `sales` — Ventas, ingresos
- 🎯 `recruitment` — Reclutamiento
- 📄 `content` — Contenido, documentos
- 📊 `data` — Análisis de datos

---

## Estructura de Directorios

```
agents/openclaw/
├── agent.py                  # Configuración principal y lógica del agente
├── README.md                 # Documentación (Inglés)
├── README.es.md              # Documentación en español (este archivo)
└── tests/
    ├── test_agent.py         # Pruebas unitarias
    └── README.md             # Documentación de pruebas
```

---

## Pruebas

Ejecuta pruebas para verificar la configuración del agente:

```bash
pytest agents/openclaw/tests/test_agent.py -v
```

---

## Ejemplos de Integración

### Con Aplicación Web Flask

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

### Con Sistema de Chat

```python
from agents.openclaw.agent import init_openclaw, generate_greeting_message

openclaw = init_openclaw()

# Configuración inicial del chat
greeting = generate_greeting_message(openclaw)
print(greeting)

# En la respuesta (ejemplo)
user_query = "¿Qué emojis puedes usar?"
emoji_list = openclaw.emoji_config.list_emojis_formatted()
response = f"{emoji_list}"
print(response)
```

---

## Personalización

### Añadir Nuevos Emojis

Extiende la clase `EmojiConfig` para añadir emojis personalizados:

```python
from agents.openclaw.agent import EmojiConfig

class CustomEmojiConfig(EmojiConfig):
    def __init__(self):
        super().__init__()
        self.emotions["custom"] = "🎪"
        self.work["custom_work"] = "🏭"
```

### Cambiar Saludo

```python
from agents.openclaw.agent import init_openclaw

openclaw = init_openclaw(
    greeting="¡Hola! Soy Kai, tu asistente personal. ¿En qué puedo ayudarte?"
)
```

### Cambiar Idioma

```python
from agents.openclaw.agent import init_openclaw

openclaw = init_openclaw(language="en")
```

---

## Agentes Relacionados

- [Agente de Comunicación de Selección](/agents/selection/) — Automatización de correos para reclutamiento
- [Agente de Soporte](/agents/support/) — Automatización de soporte al cliente

---

## Soporte e Incidencias

Para reportar problemas, solicitar características o contribuir:

1. Revisa pruebas existentes en `tests/`
2. Actualiza pruebas cuando modifiques el comportamiento del agente
3. Documenta cualquier nueva característica en este README

---

**Última Actualización**: 2024-12-01
**Responsable**: Equipo de Ingeniería de IA de Nexova

// como correr openclaw: python agents/openclaw/agent.py
