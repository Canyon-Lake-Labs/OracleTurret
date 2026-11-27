# Privacy

This is the consumer build. It was stripped of the operator telemetry and
personal data that were in the private release.

## Removed

- **Message / command / join / moderation / AI / economy / security logs.** The
  loggers now discard everything; no `logs/` directory is created.
- **Command audit trail.** `commands_audit.jsonl` is no longer written or read.
- **Member lifecycle history.** Join, leave, ban, nickname, role, avatar and
  username change tracking is disabled.
- **Transcript files.** Tickets still post a transcript in Discord, but nothing
  is written to `transcripts/` on disk.
- **Purge history.** `purge_history.json` is no longer written.
- **Relay console echo.** The relay no longer prints other users' messages to
  stdout.
- **Usage counters.** `stats.json` is memory-only; it is not written to disk.
- **Personal infrastructure.** Hard-coded LAN addresses, SSH hosts, usernames,
  home paths, and the operator account ID were removed. The Ollama host defaults
  to `127.0.0.1`, and the operator ID comes from `OPERATOR_CONSOLE_ID`.
- **Dashboard auto-authentication.** The web dashboard is off by default, binds
  to `127.0.0.1`, and refuses to start without `WEB_DASHBOARD_PASSWORD`.

## What is processed transiently

The bot has to read message content to run commands, apply filters, and (if you
enable AI moderation) ask a model. That happens in memory. If AI is enabled, the
message text is sent to your configured `OLLAMA_HOST`, which defaults to
`127.0.0.1:11434`. Nothing is sent to Canyon Lake Labs.

## What is still local

Functional state you create by using the bot (warnings, tickets, settings,
economy) is stored on your machine, in the bot's working directory. It is never
sent to Canyon Lake Labs. Delete those files at any time to reset the bot.

The bot talks to Discord, and optionally to your local Ollama server, your
`yt-dlp` sources, and nothing else that is hard-coded.

## Logs

If a component prints to the terminal, that is stdout, not a file. Nothing is
persisted to `logs/`.
