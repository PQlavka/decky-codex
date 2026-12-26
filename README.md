![Decky Codex — Talk to Codex on your Steam Deck](assets/banner.png)

# Decky Codex

[![Latest release](https://img.shields.io/github/v/release/PQlavka/decky-codex?color=3795da)](https://github.com/PQlavka/decky-codex/releases/latest)
[![Release downloads](https://img.shields.io/github/downloads/PQlavka/decky-codex/total?color=158477)](https://github.com/PQlavka/decky-codex/releases)
[![MIT license](https://img.shields.io/badge/license-MIT-5865ab)](LICENSE)

[English](#english) · [Русский](#русский) · [Roadmap / Планы](ROADMAP.md) · [Issues](https://github.com/PQlavka/decky-codex/issues)

## English

Use Codex from the Steam Deck Quick Access menu without leaving your game. Type a question or hold **L4 + R4 for two seconds** to start a voice draft. Review the text before sending it.

**[Download the latest release](https://github.com/PQlavka/decky-codex/releases/latest)** · [Install](#install) · [Controls](#controls) · [Build from source](#build-from-source)

This independent Decky Loader plugin uses the official Codex CLI and its local App Server. The interface and local dictation support English and Russian. This project is unaffiliated with OpenAI and Valve.

### Voice demo

Hold **L4 + R4**, dictate a question and check the draft. Select the arrow to send. These previews use the plugin UI with a sample conversation.

<p>
  <img src="assets/voice.gif" width="31%" alt="Voice draft from recording to reply">
  <img src="assets/chat-en.png" width="31%" alt="Follow-up about available storage">
  <img src="assets/settings-en.png" width="31%" alt="English UI and Whisper settings">
</p>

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

## Language and voice

Open the sliders → **Interface language** to follow Steam (Russian for Russian locales, English otherwise) or choose a language. **Dictation language** follows the interface by default. Choose **English · Whisper** or **Русский · Vosk** independently. These preferences persist across restarts.

Russian works out of the box. When English dictation is selected, either ZIP automatically downloads the whisper.cpp CPU runtime from PyPI and Whisper base.en Q5_1 from Hugging Face (~65 MB total). The chat stays usable during setup. Wait for **Whisper ready** in Settings, then tap the mic or use the shortcut. Downloads never start recording. If setup fails, check your connection and free space, then select **Retry Whisper download**.

Files are verified with SHA-256 and reused from `~/homebrew/data/DeckyCodex/whisper/` on a standard installation. Once cached, transcription works offline. To reclaim space, select Russian dictation and remove that cache folder with the plugin stopped.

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

| Mode | Behavior |
| --- | --- |
| Read only | Default. Read-only sandbox. Review any request to run a command outside it. |
| On request | Workspace writes allowed. You review escalation requests. |
| Auto review | Workspace writes allowed. A model reviews requests to expand access. |
| Full access | No sandbox or command approval prompts. Commands run as `deck`. Restarts reset this mode to read-only. |

- PipeWire captures the default microphone only while recording. Vosk and Whisper process audio locally in memory. Codex receives submitted text and any context it uses for the task.
- The shortcut reads the built-in controller without taking exclusive control. A game can still respond to the same buttons.
- The CLI manages credentials and session history. Remote Control settings affect the whole device. When previously enabled, the managed service starts after sign-in. Disabling it can interrupt other sessions.
- The plugin looks for `codex` in `~/.local/bin`, `/usr/local/bin` and `/usr/bin`. A fresh install verifies the pinned package SHA-256, installs it under `~/.local/share/decky-codex/`, and creates `~/.local/bin/codex`. It does not require sudo.
- Removing the plugin through Decky leaves the CLI, credentials, history and Remote Control service in place. To stop the service and sign out, run `codex app-server daemon stop` and `codex logout` locally. This disconnects remote clients.

## Troubleshooting

- **Sign-in takes a while.** Wait for the CLI to finish saving the session. If needed, use **Check again**. Check `codex login status` in Konsole. Do not post a device code or credentials in an issue.
- **No audio.** Check the default input and mute state in SteamOS. Try a short sentence in the selected dictation language. The model may mishear proper names and technical terms.
- **Missing tab.** The standalone shortcut needs Decky’s tab API v3. Try the plugin entry inside Decky. If the menu layout changes after a Steam update, report the Steam and Decky versions.
- **CLI download fails.** Install the Full ZIP. An existing CLI is left in place. Version 0.180.0 was tested.

## Build from source

The React frontend in `dist/index.js` runs directly in Decky. No Node build step is required. The backend uses Python, PipeWire, curl, tar and sha256sum. QR display uses qrencode. English dictation uses the native x86-64 libraries from pywhispercpp 1.5.3. No pip installation is required.

On Linux with Python 3.10+ and curl, run these commands from the repository root.

```sh
python3 -m unittest discover -s tests
python3 build.py --full
cd release
sha256sum -c SHA256SUMS
```

Omit `--full` for the standard ZIP only. The builder caches pinned upstream downloads in `.cache/`, verifies their hashes and packages an explicit file list. Release artifacts are written to `release/`. See [third-party notices](THIRD_PARTY_NOTICES.md) for bundled components.

---

## Русский

Decky Codex открывает чат с Codex в меню быстрого доступа Steam Deck. Можно напечатать запрос или удерживать **L4 + R4 две секунды**, чтобы надиктовать черновик. Перед отправкой текст можно исправить.

Плагин использует официальный Codex CLI и локальный App Server. Это независимый проект, не связанный с OpenAI и Valve.

### Как выглядит чат

Удерживайте **L4 + R4**, произнесите вопрос и проверьте черновик. Для отправки нажмите стрелку. На иллюстрациях показан интерфейс плагина с примером диалога.

<p>
  <img src="assets/chat-ru.png" width="36%" alt="Диалог о свободном месте на диске">
  <img src="assets/settings-ru.png" width="36%" alt="Языки интерфейса и диктовки">
</p>

### Установка и вход

Понадобятся SteamOS со стандартным пользователем `deck` (UID 1000), [Decky Loader](https://github.com/SteamDeckHomebrew/decky-loader) и аккаунт с доступом к Codex. Оставьте около 1,3 ГБ для CLI и службы Remote Control сверх места для плагина.

1. Скачайте один архив из [последнего релиза](https://github.com/PQlavka/decky-codex/releases/latest). [DeckyCodex.zip](https://github.com/PQlavka/decky-codex/releases/latest/download/DeckyCodex.zip) (~51 МиБ) использует установленный CLI или скачивает его при запуске (~200 МБ). [DeckyCodex-Full.zip](https://github.com/PQlavka/decky-codex/releases/latest/download/DeckyCodex-Full.zip) (~242 МиБ) уже содержит CLI. Оставьте ZIP запакованным. Архивы Source code для установки через Decky не подходят.
2. Откройте **… → Decky → Настройки** и включите режим разработчика. В настройках разработчика выберите **Install Plugin from ZIP** и укажите скачанный архив.
3. Откройте вкладку **Codex** в меню быстрого доступа или **Decky Codex** в списке плагинов.
4. Если вы уже вошли в Codex CLI, сразу откроется чат. Иначе отсканируйте QR-код телефоном или откройте указанный адрес OpenAI. Введите одноразовый код только на странице OpenAI. Никому не показывайте код и экран входа.
5. Плагин сам проверит вход. Если код недоступен, проверьте разрешение на вход по коду устройства в настройках безопасности ChatGPT или рабочего пространства. Подробнее в [инструкции OpenAI](https://developers.openai.com/codex/auth/).

### Язык и голос

Нажмите значок с ползунками → **Язык интерфейса**. По умолчанию для русской локали Steam используется русский, для остальных — английский. В разделе **Язык диктовки** можно оставить «Как в интерфейсе» или выбрать язык отдельно. Настройки сохраняются после перезапуска.

- **Русский · Vosk** работает сразу. Оба архива содержат русскую модель.
- **English · Whisper** автоматически загружает движок whisper.cpp с PyPI и модель base.en Q5_1 с Hugging Face. Для обоих архивов это около 65 МБ при первом выборе. Во время загрузки можно писать в чат. Дождитесь надписи «Whisper готов» и включите микрофон. Сама загрузка запись не запускает.

Плагин проверяет SHA-256 файлов и сохраняет их в `~/homebrew/data/DeckyCodex/whisper/` при стандартной установке. После загрузки распознавание работает без сети. Для входа и ответов Codex нужен интернет. Чтобы освободить место, выберите русскую диктовку, остановите плагин и удалите папку кеша Whisper.

### Управление

| Действие | Как выполнить |
| --- | --- |
| Вызвать чат с записью | Удерживайте верхние задние кнопки **L4 + R4** две секунды. Игра тоже может реагировать на них. Сочетание можно отключить в настройках. |
| Записать фразу | Нажмите микрофон касанием или кнопкой **A**. Нажмите квадрат для распознавания. Запись остановится сама через 30 секунд. |
| Отменить запись | Нажмите **B** или **×**. Предыдущий черновик сохранится. |
| Отправить | Проверьте текст и нажмите стрелку вверх в поле ввода. Голосовой ввод сам ничего не отправляет. |
| Перемещаться по чату | Стрелки над полем ввода переключают сообщения и прокручивают длинные ответы. |
| Управлять чатами | Часы открывают историю, **+** создаёт новый чат, ползунки открывают настройки. |

История включает локальные чаты Decky, Remote Control и Codex exec. Сеансы TUI, архив и задачи субагентов скрыты. Открытый чат и список истории обновляются раз в десять секунд. **Удаление навсегда убирает чат из общей истории Codex на устройстве.** При создании нового чата прежние сохраняются.

### Доступ и конфиденциальность

Новые чаты работают в `/home/deck`, продолженные сохраняют прежнюю рабочую папку. Учтите, какие личные файлы доступны в ней.

| Режим | Права |
| --- | --- |
| Только чтение | По умолчанию. Вы решаете, разрешить ли команду за пределами песочницы. |
| По запросу | Разрешено изменение файлов в рабочей папке. Вы подтверждаете расширение прав. |
| Автопроверка | Разрешено изменение файлов в рабочей папке. Запросы на расширение прав оценивает модель. |
| Полный доступ | Команды выполняются от имени `deck` без песочницы и подтверждений. После перезапуска включается «Только чтение». |

PipeWire захватывает звук с основного микрофона только во время записи. Vosk и Whisper обрабатывают звук локально в памяти. Codex получает отправленный текст и контекст задачи.

CLI хранит авторизацию и историю. Плагин ищет CLI в `~/.local/bin`, `/usr/local/bin` и `/usr/bin`. При новой установке он проверяет SHA-256 пакета, устанавливает CLI в `~/.local/share/decky-codex/` и создаёт ссылку `~/.local/bin/codex`. Права sudo не требуются.

Remote Control действует на всё устройство. Если служба была включена, она запустится после входа. Удаление плагина сохраняет CLI, авторизацию, историю и службу. Чтобы остановить службу и выйти из аккаунта, выполните в Konsole `codex app-server daemon stop`, затем `codex logout`. Удалённые клиенты отключатся.

### Если что-то пошло не так

- **Вход затянулся.** Дождитесь сохранения сеанса, затем нажмите «Проверить ещё раз». В Konsole можно проверить `codex login status`. Не публикуйте коды и данные авторизации.
- **Нет звука.** Проверьте вход и выключатель микрофона в SteamOS. Произнесите короткую фразу на выбранном языке.
- **Whisper не загрузился.** Проверьте доступ к PyPI и Hugging Face, свободное место и нажмите «Повторить загрузку Whisper».
- **Пропала вкладка.** Для неё нужен Decky Tabs API v3. Откройте плагин из списка Decky. Если проблема возникла после обновления, укажите версии Steam и Decky в отчёте.
- **CLI не скачивается.** Установите Full ZIP. Существующий CLI сохранится. Проверена версия 0.180.0.

### Сборка

В Linux с Python 3.10+ и curl выполните [команды из английского раздела](#build-from-source) в корне репозитория. Сборка React через Node не требуется. Без `--full` создаётся только обычный ZIP. Загрузки кешируются в `.cache/`, архивы и контрольные суммы появятся в `release/`. См. [сведения о сторонних компонентах](THIRD_PARTY_NOTICES.md).

## License / Лицензия

The original plugin code is available under the [MIT License](LICENSE). Third-party components and the Codex icon retain their [respective licenses](THIRD_PARTY_NOTICES.md).

Авторский код плагина доступен по [лицензии MIT](LICENSE). Для сторонних компонентов и значка Codex действуют [отдельные лицензии](THIRD_PARTY_NOTICES.md).
