<p align="center">
  <img src="overlay/AppIcon.png" width="128" alt="Zero Eyes">
</p>

# Zero Eyes

Reads your AI coding agent's answers aloud on macOS, so you can look away from the screen and still follow the work.

<p align="center">
  <a href="docs/overview.mp4"><img src="docs/overview-poster.png" width="800" alt="Zero Eyes overview video, 1 minute 34 seconds, with voiceover"></a>
</p>

<p align="center"><a href="docs/overview.mp4">Watch the overview video (1:34, with sound)</a></p>

<p align="center">
  <img src="docs/demo.gif" width="800" alt="Three Claude Code answers go into one Zero Eyes queue. The floating bar pauses, plays, skips to the next answer and goes back to the previous one">
</p>

<p align="center"><a href="docs/demo.mp4">Watch the demo with sound</a></p>

- **Speaks the answer, not your screen.** Each finished answer is read once, from the text the agent actually produced.
- **One shared queue.** Claude Code, OpenCode, Antigravity and any text you select can all speak through the same player; the newest three wait, the rest are dropped so nothing goes stale.
- **A floating bar you can actually use.** Pause, stop, step through recent answers, jump by sentence, change speed, adjust app volume, or mute everything while the queue keeps draining silently.
- **Knows which app is talking.** Names the app at the start of speech and on the overlay's first line (`Antigravity`, `Claude`, `T3 Code`, `OpenCode`, `Google Chrome`, and so on).
- **Select text and press a key.** A macOS Service reads the selection in any app.
- **Reply by voice.** Press the reply shortcut, speak, and your words are transcribed on this Mac and pasted into the app in front.

## Requirements

- macOS 13 or later
- `python3`
- Optional: a Premium or Enhanced English voice, which sounds much better than the
  built-in compact ones. Add one in System Settings › Accessibility › Spoken Content ›
  System Voice › Manage Voices; the player picks the best installed one on its own.
- Optional: [`edge-tts`](https://github.com/rany2/edge-tts) for Microsoft Edge's Read
  Aloud voices (`ENGINE="edge"`): `python3 -m pip install --user edge-tts`. The installer
  pins whichever `python3` can import it into the player's shebang, because hooks run
  with a minimal PATH where the wrong interpreter would be found.
- Xcode command line tools are optional. With `swiftc` the installer builds the overlay;
  without it, the installer downloads the prebuilt overlay from the latest GitHub release.
- [`whisper-cpp`](https://github.com/ggml-org/whisper.cpp) is optional, for voice replies:
  `brew install whisper-cpp`. The speech model (`ggml-base.en`, about 148 MB) is downloaded
  on first use.

By default the Mac's own voices speak, offline. Set `ENGINE="apple" | "edge" | "say"`
in the config to choose.

## Install

With Homebrew:

```sh
brew install pawantekchandani/tap/zero-eyes
zero-eyes-setup
```

Run `zero-eyes-setup` again after each `brew upgrade zero-eyes`.

Or from a clone:

```sh
git clone https://github.com/pawantekchandani/zero-eyes.git
cd zero-eyes
scripts/install.sh
```

That installs the player to `~/.local/bin/zero-eyes`, builds (or downloads) and starts the overlay, adds the login agent, wires the Claude Code Stop hook, links the OpenCode plugin, adds the Antigravity watcher (when `~/.gemini/antigravity` exists), and copies the three macOS Services.

Install one piece at a time with `scripts/install.sh --only player|overlay|launchagent|claude-code|opencode|antigravity|services`.

See what is installed and what is missing with `scripts/install.sh --check` (or `zero-eyes-setup --check`). It changes nothing, prints the fix for each missing item, and also runs at the end of a full install.

Then assign shortcuts in **System Settings › Keyboard › Keyboard Shortcuts › Services**: `Zero Eyes Read` (suggested ⌃⌥Z), `Zero Eyes Stop` (suggested ⌃⌥X) and `Zero Eyes Reply` (suggested ⌃⌥R).

Test it:

```sh
printf '%s' "Zero Eyes is installed." | ~/.local/bin/zero-eyes
```

## Linux

The player, the Claude Code hook and the OpenCode plugin also work on Linux. The overlay, the Services, the login agent and voice replies are macOS only.

Requirements: `python3`, `espeak-ng` (or [`piper`](https://github.com/rhasspy/piper) with a voice model set in `PIPER_MODEL`), and an audio player: `paplay`, `pw-play`, `ffplay`, `mpv` or `aplay`. Edge voices make MP3, so they also need `ffplay` or `mpv`.

```sh
sudo apt install espeak-ng pulseaudio-utils   # Debian / Ubuntu
scripts/install-linux.sh
```

`scripts/install-linux.sh --check` shows what is missing. `scripts/install-linux.sh --uninstall` removes it; add `--purge` to also delete the config and state. Control playback with `zero-eyes --pause`, `--stop`, `--next` and `--prev`, for example from desktop shortcuts.

## Use

The overlay appears with the first thing spoken and can be dragged anywhere; it remembers its place and whether it was collapsed.

| Button | Action |
| --- | --- |
| ⏮ / ⏭ | previous / next answer in the shared history |
| ⏯ | pause, resume; when idle, replay the last answer |
| ⏹ | stop and clear the queue |
| 🔇 | mute all output — the queue keeps draining, nothing piles up |
| − / + | speech rate in 10% steps; applies from the next part of the answer now playing |
| 🎤 | reply by voice: press to start, press again to send |
| ⌃ / ⌄ | collapse to a small pill |
| Send to Dock | minimize the overlay to the Dock; click the Dock icon to bring it back |
| ✕ | menu to **Run permanently minimized** (starts minimized in Dock across launches), **Minimize to Dock now**, or **Close overlay** |
| Seek slider | drag to jump forward or back by part/sentence inside the current answer |
| Volume slider | per-app playback volume (0–100%); only changes Zero Eyes's own audio, not Mac system volume |

Buttons redraw at once on click with role- and state-based colors; the player catches up in the background.

From the terminal:

```sh
printf '%s' "text" | zero-eyes   # queue it
zero-eyes --now                  # state as one JSON line
zero-eyes --stop | --pause | --mute | --next | --previous | --replay
zero-eyes --seek 2               # jump to 0-based part N of current answer
zero-eyes --rate-up | --rate-down
zero-eyes --volume 75 | --volume-up | --volume-down
zero-eyes --reply                # start a voice reply; run again to send
```

## Reply by voice

1. Press `Zero Eyes Reply` (or the 🎤 button). Speech stops and a sound plays.
2. Speak. Press again, or stop talking for 2 seconds, to finish.
3. `whisper-cli` transcribes the recording on this Mac. The audio file is deleted.
4. The text is pasted into the app in front. With `REPLY_SUBMIT="true"`, Return is pressed too.

The overlay asks for two permissions for **Zero Eyes Overlay**: Microphone (to record)
and Accessibility (to paste). Without Accessibility the text stays on the clipboard and
the overlay says "Reply copied. Press Command V." The overlay is ad-hoc signed, so after
a rebuild macOS may ask again.

## Features

- **Tables are read aloud.** Each row is spoken as `Header: value, Header: value.`, between "Table." and "End of table.", instead of being skipped.
- **Clean spoken output.** Strips markdown syntax, code blocks, git commit hashes/ranges, and repeated diff or divider symbols (`+++---`, `===`, `---`), arrows, bullets, emoji and the symbols `\`, `~`, `^`, `=` and `_` before reading aloud. Long numbers such as `1420771` or `12,34,567` are read as one full number, not digit by digit.
- **Fast start & natural Edge intonation.** Local engines split into a short 160-character first part then 250-character parts so sound starts fast; `ENGINE="edge"` groups **4 sentences per part** (smaller final chunk) to keep Microsoft Edge's modulation natural.
- **Crisp 0.2 s gap between parts.** On macOS, a persistent `AVFoundation` audio helper (`ZeroEyesAudio`) trims leading/trailing TTS silence and plays parts back-to-back with a ~0.2 s pause instead of re-opening audio per part.
- **Jump by sentence.** A stepped seek slider in the overlay (and `zero-eyes --seek N`) lets you jump forward or back across parts of the current answer; a paused answer stays paused at the new part.
- **Per-app volume control.** Adjust Zero Eyes's own playback volume (0–100%) from the overlay slider or `--volume` flags without changing macOS's system output volume.
- **Spoken app prefix.** Each answer begins by speaking the source app name (for example `Antigravity.` or `Claude.`), so you know where it came from without looking.
- **Instant Previous and Replay.** Fetched parts are cached in the state folder (the newest 60 answers), so a replayed answer starts at once.
- **Live speed change.** Each part is fetched at the rate set at that moment, so − / + changes the answer that is playing, not only the next one.
- **Clean pause between answers.** While one answer plays, the first part of the next waiting answer is pre-fetched, so the next answer starts cleanly after a ~1 s pause.
- **Responsive, color-coded overlay.** Play, Pause, Stop, Next, Previous, Mute, Speed, Volume and Mic show their role and live state with distinct semantic colors as soon as they are clicked.
- **Dock & permanent minimize.** Minimize to the Dock for now, or enable **Run permanently minimized** under the `✕` menu so the overlay stays hidden in the Dock across launches and new speech.

## How it compares

| | Zero Eyes | [Aloud](https://github.com/softcane/aloud) | [AgentsRoom](https://agentsroom.dev/features/read-aloud) Read Aloud |
|---|---|---|---|
| Price | Free, MIT | Free, MIT | Paid Pro tier, uses voice credits |
| What is read | Every full answer, automatically | A short summary per answer; a hotkey reads the full answer | The last answer, a selection or a file, on click; optional AI summary |
| Where speech is made | On your Mac (Apple voices) by default; Edge voices optional | On your Mac | On AgentsRoom servers; no offline voice |
| Agents | Claude Code, OpenCode, Antigravity, any app through a macOS Service | Claude Code, Codex | Agents run inside the AgentsRoom app |
| Controls | Floating bar: pause, stop, previous, next, seek, speed, app volume, mute; shared queue | Hotkeys | Speaker button with progress, pause and stop |
| Reply by voice | Yes, transcribed on your Mac | No | Separate dictation feature |
| Platforms | macOS; Linux player | macOS | AgentsRoom desktop app |

## How the queue behaves

One worker plays items in order, one at a time. Only the newest three may wait; a fourth arrival drops the oldest waiting item. Whatever is already speaking is never cut off. That keeps a fast agent from building a backlog you hear ten minutes later, while still letting two quick answers from different sessions both get heard.

## Integrations

| Harness | How | Where |
| --- | --- | --- |
| Claude Code (CLI, desktop, T3) | Stop hook speaks `last_assistant_message` | `integrations/claude-code/` |
| OpenCode | Plugin speaks finished answers; `/zero-eyes`, `/zero-eyes-stop` | `integrations/opencode/` |
| Antigravity (app) | A LaunchAgent watches `~/.gemini/antigravity/conversations/` every 3 seconds and speaks each finished answer | `integrations/antigravity/` |
| Any app, selected text | macOS Services: `Zero Eyes Read`, `Zero Eyes Stop` | `integrations/macos-service/` |
| Anything else | `printf '%s' "$text" \| zero-eyes` | `integrations/generic/example.sh` |

Per-session rules (speak only certain roles, mute a session) are configuration, not code: see [docs/apps.md](docs/apps.md).

## Configuration

`~/.config/zero-eyes/config`:

| Key | Default | Meaning |
| --- | --- | --- |
| `ENGINE` | `apple` | `apple` = the Mac's own voices, offline (`auto` means the same); `edge` = Edge voices only; `phonon` = [Phonon 31M](https://huggingface.co/gradium/phonon-31m-en), offline, English, needs `uv tool install ptts`; `say` = `say` speaks directly |
| `APPLE_VOICE` | empty | Apple voice name or identifier; empty = the best installed English voice (Premium, then Enhanced, then the system voice) |
| `VOICE` | `en-IN-PrabhatNeural` | Edge voice; `edge-tts --list-voices` shows all |
| `RATE` | `+0%` | speaking rate, for every engine |
| `VOLUME` | `+0%` | Edge synthesis volume |
| `APP_VOLUME` | `100` | per-app playback volume (`0`–`100`); does not change Mac system volume |
| `PITCH` | `+0Hz` | Edge pitch |
| `MUTED` | `false` | muted at start |
| `AUTO_READ` | `true` | whether OpenCode auto-read starts on |
| `REPLY_MODEL` | empty | whisper model file; empty = `ggml-base.en`, downloaded on first use |
| `REPLY_LANGUAGE` | `en` | language passed to whisper |
| `REPLY_SUBMIT` | `false` | press Return after pasting a reply |
| `REPLY_SILENCE` | `2` | seconds of silence that end a reply; `0` = only the shortcut ends it |

Details, state files and overrides: [docs/configuration.md](docs/configuration.md).

## Notes

- By default speech uses the Mac's own voices and stays on your machine.
- `ENGINE="edge"` uses Microsoft Edge's own Read Aloud voice endpoint through the unofficial [`edge-tts`](https://github.com/rany2/edge-tts) package. No key, no account, no quota — and no guarantee: it is undocumented and Microsoft can change or block it at any time. Using that endpoint is your call and your responsibility.
- Nothing leaves your machine except, with `ENGINE="edge"`, the text sent to that voice endpoint. Voice replies are transcribed locally. No telemetry, no accounts.
- State is per-user, in `~/Library/Application Support/Zero Eyes` (mode 700): the queue, the last 50 answers, and the current item. Delete that folder to clear history.
- Not affiliated with ZeroEyes Inc. or any other company of a similar name — this is an independent listening tool for your own machine, not a security or surveillance product.
- The overlay is ad-hoc signed and built locally; it is not notarized, and it is started by path rather than through LaunchServices for that reason.

## Uninstall

```sh
scripts/uninstall.sh           # remove the install, keep config and history
scripts/uninstall.sh --purge   # also remove config, state and backups
```

## License

MIT — see [LICENSE](LICENSE).
