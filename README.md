# Oracle Turret 1.0

The original small Oracle Turret Discord bot: `!ping`, `!roll`, `!joke`,
`!kick`, `!ban`, `!clear`, `!whoami`, `!botinfo`, welcome messages, and a small
operator console.

This consumer build no longer prints every Discord message to the terminal, and
the token can come from the environment.

## Setup

```sh
python3 -m venv .venv
. .venv/bin/activate
pip install -r requirements.txt

export DISCORD_TOKEN="your-bot-token"
echo "your-username" > whitelist.txt
python3 bot.py
```

`whitelist.txt` controls who can use the moderation commands. `channelids.txt`
is only used by the console `send` command.

## License

Canyon Lake Labs License 2.0 — see [LICENSE](LICENSE). Not open source.
