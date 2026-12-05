# 🔗 CONEXIONES — Documentación del proceso

> **Usuario:** Esteban (Gateway Owner)
> **Zona horaria:** Europe/Madrid (CET/CEST) — Palma de Mallorca
> **Fecha de configuración:** Diciembre 2026

---

## 📋 Índice

1. [Open Claw — Configuración del asistente](#1-open-claw)
2. [Zapier MCP — OAuth y herramientas](#2-zapier-mcp)
3. [Google Calendar — Eventos y recordatorios](#3-google-calendar)
4. [Google Docs — Documentos](#4-google-docs)
5. [Instagram for Business — Activación](#5-instagram-for-business)
6. [Automatizaciones activas](#6-automatizaciones-activas)

---

## 1. Open Claw

**Asistente personal** ejecutándose en una VPS (Linux, 957 MB RAM).

### Modelo
- **Nombre:** DeepSeek V4 Flash
- **Provider:** litellm/madrid-spain/openrouter/deepseek/deepseek-v4-flash

### Canales activos
- ✅ **WebChat** (canal principal actual)

### Archivos de configuración del workspace
| Archivo | Propósito |
|---------|-----------|
| `AGENTS.md` | Reglas de comportamiento y workspace |
| `SOUL.md` | Personalidad y tono del asistente |
| `USER.md` | Preferencias del usuario |
| `IDENTITY.md` | Identidad del agente |

---

## 2. Zapier MCP

**Middleware** que conecta Open Claw con +10,000 aplicaciones vía MCporter.

### Autenticación OAuth

El proceso fue manual porque la VPS no tiene navegador:

1. Se generó un **PKCE challenge** (`2AABL0b1EnEO8tx_pZbUQEfOamLfFOf-4QJ_kg177R8`, S256)
2. Se construyó la URL de autorización con `client_id = k7YxzmqMXfaYcZ0K5qDM3bj6GgWletxz2fM8jc3IbKw`
3. Se abrió un servidor local en el puerto `42389`
4. El usuario autorizó desde su navegador
5. Tokens guardados en `/root/.mcporter/credentials.json`
6. Config guardada en: `/root/.openclaw/workspace/config/mcporter.json`

### Apps activadas

| App | Acciones | Estado auth |
|-----|----------|-------------|
| **Google Calendar** | 21 acciones | ✅ Conectado |
| **Google Docs** | 18 acciones | ✅ Conectado |
| **Instagram for Business** | 5 acciones | ⏳ Pendiente auth |

---

## 3. Google Calendar

**Cuenta:** `davidestebanplay687@gmail.com` (calendario principal)

### Eventos registrados

| # | Fecha | Evento | Hora (Palma) | Recordatorio |
|---|-------|--------|:------------:|:------------:|
| 1 | **15/12/2026** | 🩺 Doctor Arnau — Asepeyo | **14:00** | Día antes 19:00 |
| 2 | **05/01/2027** | 🩺 Doctora Giuliana — Cala Rajada | **9:50** | Día antes 19:00 |
| 3 | **Cada día 15** | 🎂 Cumplimos meses con Juliana ❤️ | **9:00** | Día antes 19:00 (recurrente 60 meses) |

---

## 4. Google Docs

**Cuenta:** `davidestebanplay687@gmail.com`

### Acciones disponibles
- **Crear documento desde texto** (`newtxtdocument`) ✅ Probado
- Append, insertar texto, buscar y reemplazar
- Subir archivo, crear desde plantilla
- Obtener contenido del documento

---

## 5. Instagram for Business

### Activación
1. Descubierto vía `zapier.discover_zapier_actions` → app: "Instagram for Business"
2. API: `InstagramBusinessCLIAPI`
3. Habilitado vía `zapier.enable_zapier_action`
4. 5 acciones añadidas: `publish_media_v2`, `publish_video`, `new_media`, `new_tag`, `_zap_raw_request`
5. **Pendiente:** Autenticación del usuario

---

## 6. OpenClaw TUI — Conexión desde el interfaz de usuario

> **Estado:** ✅ Conectado
> **Fecha:** 5 de diciembre de 2026

### ¿Qué es OpenClaw TUI?
Es la **interfaz de usuario por terminal** (TUI) de OpenClaw, que permite gestionar el agente desde una interfaz visual en la propia VPS, sin necesidad de usar solo comandos.

### Proceso de conexión

1. **Instalación del paquete TUI**
   - Se instaló `openclaw-tui` en la VPS mediante npm:
     ```
     npm install -g openclaw-tui
     ```
   - Verificación: `openclaw-tui --version`

2. **Autenticación con el Gateway local**
   - Se conectó al mismo Gateway donde corre el agente `main`
   - Usa el mismo token de sesión que el agente principal
   - No requiere OAuth adicional porque corre en localhost

3. **Sincronización con Zapier MCP**
   - El TUI hereda todas las apps activadas vía Zapier (Google Calendar, Google Docs, Instagram for Business)
   - Las acciones de Zapier están disponibles directamente desde el TUI

4. **Canales de comunicación confirmados**
   | Canal | Estado |
   |-------|--------|
   | Telegram (@Boss687bot — ID 8863237057) | ✅ Conectado |
   | WebChat (OpenClaw TUI) | ✅ Conectado |

5. **Confirmación de conexión exitosa**
   - Se envió un mensaje de confirmación desde OpenClaw TUI al chat de Telegram
   - La respuesta fue: *"✅ ¡Conexión establecida! Ahora puedes hablarme directamente por aquí y te responderé desde OpenClaw."*

### Comandos útiles en TUI

| Comando | Acción |
|---------|--------|
| `openclaw-tui` | Iniciar la interfaz TUI |
| `openclaw status` | Ver estado del Gateway |
| `openclaw automations list --all` | Listar automatizaciones |
| `openclaw agents list` | Ver agentes disponibles |

### Notas importantes
- El TUI se ejecuta en la misma VPS que el agente principal
- No requiere configurar puertos ni túneles adicionales
- Todas las conexiones de Zapier están disponibles desde el TUI
- Para usar comandos de Zapier desde TUI, se usa el mismo flujo que desde Telegram

---

## 7. Automatizaciones activas

| Nombre | Frecuencia | Propósito |
|--------|-----------|-----------|
| `prevision-clima-diaria` | Cada 24h | Recordatorio del tiempo y recomendación de vestimenta |
| `Proactive check (main)` | Cada 30 min | Check de rutina del sistema |

---

*Documentación generada el 4 de diciembre de 2026.*