# Decky Codex

Use Codex from the Steam Deck Quick Access menu without leaving your game. Type a question or hold **L4 + R4 for two seconds** to start a voice draft. Review the text before sending it.

**[Download the latest release](https://github.com/PQlavka/decky-codex/releases/latest)** · [Install](#install) · [Controls](#controls) · [Build from source](#build-from-source)

This independent Decky Loader plugin uses the official Codex CLI and its local App Server. The interface and bundled speech recognizer are currently **in Russian**. You can type prompts in English. This project is unaffiliated with OpenAI and Valve.

## Install

You need a Steam Deck running SteamOS with the standard `deck` user (UID 1000), [Decky Loader](https://github.com/SteamDeckHomebrew/decky-loader), and an account with Codex access. Allow about 1.3 GB of free space beyond the plugin for the CLI and optional Remote Control service.

| Download | Size | What happens on first launch |
| --- | ---: | --- |
| [DeckyCodex.zip](https://github.com/PQlavka/decky-codex/releases/latest/download/DeckyCodex.zip) | ~51 MiB | Reuses the installed CLI or downloads the official package (~200 MB). |
| [DeckyCodex-Full.zip](https://github.com/PQlavka/decky-codex/releases/latest/download/DeckyCodex-Full.zip) | ~242 MiB | Includes the CLI package. Choose this if downloads on the Deck are unreliable. |

Both builds include the same local Vosk model. Both need internet access for ChatGPT sign-in and Codex responses.

1. Download **one** plugin ZIP from Releases. Keep it zipped. GitHub’s automatically generated source archives are for developers.
2. Open **… → Decky → Settings**, enable developer mode, then choose **Install Plugin from ZIP** in the developer settings. Select the downloaded file.
3. Open the **Codex** tab in the Quick Access menu. You can also find **Decky Codex** in the Decky plugin list.
4. If the CLI is already signed in, the chat opens directly. Otherwise, scan the QR code with your phone or open the displayed OpenAI URL. Enter the one-time code on that page. Keep the code private and avoid streaming the sign-in screen.
5. The plugin checks the CLI session automatically. If device sign-in is unavailable, see [Codex authentication](https://developers.openai.com/codex/auth/) and check the security settings of your ChatGPT account or workspace.

## Controls

| Action | How |
| --- | --- |
| Open voice input | Hold the two upper rear buttons, **L4 + R4**, for two seconds. Disable this shortcut in Settings if the game uses those buttons. |
| Record a voice draft | Tap the microphone or focus it and press **A**. Press the square to transcribe. Recording stops after 30 seconds. |
| Cancel recording | Press **B** or select **×**. The previous draft is preserved. |
| Send | Edit your draft, then select the up arrow in the input bar. Recording alone never sends a message. |
| Navigate | Use the arrows above the input bar to move between messages or page through a long response. |
| Manage chats | Use the clock for history, **+** for a new conversation and the sliders for settings. |

History includes local Decky, Remote Control and Codex exec conversations. TUI sessions, archived chats and subagent runs are excluded. The visible chat or history list refreshes every ten seconds. **Deleting a chat permanently removes it from the shared Codex history on this device.** Starting a new chat preserves previous conversations.

## Permissions and privacy

New chats start in `/home/deck`. Resumed chats keep their existing working directory. Consider what personal files are available there before enabling writes.

| Russian label | Behavior |
| --- | --- |
| Только чтение | Default. Read-only sandbox. Review any request to run a command outside it. |
| По запросу | Workspace writes allowed. You review escalation requests. |
| Автопроверка | Workspace writes allowed. A model reviews requests to expand access. |
| Полный доступ | No sandbox or command approval prompts. Commands run as `deck`. Restarts reset this mode to read-only. |

- PipeWire captures the default microphone only while recording. Vosk processes audio locally in memory. Codex receives submitted text and any context it uses for the task.
- The shortcut reads the built-in controller without taking exclusive control. A game can still respond to the same buttons.
- The CLI manages credentials and session history. Remote Control settings affect the whole device. When previously enabled, the managed service starts after sign-in. Disabling it can interrupt other sessions.
- The plugin looks for `codex` in `~/.local/bin`, `/usr/local/bin` and `/usr/bin`. A fresh install verifies the pinned package SHA-256, installs it under `~/.local/share/decky-codex/`, and creates `~/.local/bin/codex`. It does not require sudo.
- Removing the plugin through Decky leaves the CLI, credentials, history and Remote Control service in place. To stop the service and sign out, run `codex app-server daemon stop` and `codex logout` locally. This disconnects remote clients.

## Troubleshooting

- **Sign-in takes a while.** Wait for the CLI to finish saving the session. If needed, use **Проверить ещё раз** (Check again). Check `codex login status` in Konsole. Do not post a device code or credentials in an issue.
- **No audio.** Check the default input and mute state in SteamOS. Try a short Russian sentence. The model may mishear proper names and technical terms.
- **Missing tab.** The standalone shortcut needs Decky’s tab API v3. Try the plugin entry inside Decky. If the menu layout changes after a Steam update, report the Steam and Decky versions.
- **CLI download fails.** Install the Full ZIP. An existing CLI is left in place. Version 0.180.0 was tested.

## Build from source

The React frontend in `dist/index.js` runs directly in Decky. No Node build step is required. The backend uses Python, PipeWire, curl, tar and sha256sum. QR display uses qrencode. Voice input uses the bundled Linux x86-64 Vosk library.

On Linux with Python 3.10+ and curl, run these commands from the repository root.

```sh
python3 -m unittest discover -s tests
python3 build.py --full
cd release
sha256sum -c SHA256SUMS
```

Omit `--full` for the standard ZIP only. The builder caches pinned upstream downloads in `.cache/`, verifies their hashes and packages an explicit file list. Release artifacts are written to `release/`. See [third-party notices](THIRD_PARTY_NOTICES.md) for bundled components.
