# Oracle Turret 3.16.1

Oracle Turret (formerly Axiom) is a self-hosted Discord bot: moderation,
tickets and appeals, forms, economy and leveling, music, and optional local-AI
moderation. It is a single Python file by design.

This is the **consumer build** — no message logging, no command audit trail, no
member-lifecycle history, no transcript files, and no personal hostnames, IDs,
or keys. See [PRIVACY.md](PRIVACY.md).

Version **3.16.1** "Cherry".

## Requirements

- Python 3.10+
- `ffmpeg` for music (optional)
- A local [Ollama](https://ollama.com/) server for AI moderation (optional)
- A Discord application and bot token

## Setup

```sh
python3 -m venv .venv
. .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt

export DISCORD_TOKEN="your-bot-token"
export DISCORD_CLIENT_ID="your-application-id"     # optional, for invite links
export OPERATOR_CONSOLE_ID="your-user-id"          # optional, console operator

# Owners get full access. Use your own Discord user ID.
echo "123456789012345678" > owners.txt

python3 oracleturret.py
```

No root or sudo is required. The VM, CDN, and root-only operator features are
optional and disabled unless you configure them.

## Configuration

| Variable | Default | Meaning |
|---|---|---|
| `DISCORD_TOKEN` | — | Bot token. `key.txt` is a fallback. |
| `DISCORD_CLIENT_ID` | `YOUR_CLIENT_ID` | Application ID for invite links. |
| `OPERATOR_CONSOLE_ID` | `0` | Discord user ID for the console operator. |
| `OLLAMA_HOST` | `http://127.0.0.1:11434` | Local AI endpoint. |
| `WEB_DASHBOARD_ENABLED` | `false` | Enable the web dashboard. |
| `WEB_DASHBOARD_HOST` | `127.0.0.1` | Bind address. |
| `WEB_DASHBOARD_PORT` | `8000` | Port. |
| `WEB_DASHBOARD_PASSWORD` | — | Required when the dashboard is enabled. |

The dashboard will refuse to start without a password.

## Files you create

- `owners.txt` — full-access users (one ID or username per line)
- `admins.txt`, `developers.txt` — optional
- `key.txt` — optional token fallback

Everything else is created on first use and stays local.

## Versions

- `main` / `v3.16.1` — this version
- `v3.7.6` — older build
- `v1.0` — the original small bot

## License

Canyon Lake Labs License 2.0 — see [LICENSE](LICENSE). Not an open source
license.
