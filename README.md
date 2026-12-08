<div align="center">

<img src="Docs/screenshots/hero-get-started.png" alt="Buddy's four get-started screens: Your companion, One switch pauses everything, Permissions are per feature, Nothing leaves the phone">

# Buddy

### Paid-app features, back on your own phone.
No accounts · no cloud · no subscriptions · everything stays on the device

[![Download APK](https://img.shields.io/badge/Download-APK-black?style=for-the-badge&logo=android)](https://github.com/akibh-dev/my-companion/releases/latest)

[![Android CI](https://github.com/akibh-dev/my-companion/actions/workflows/android.yml/badge.svg?branch=main)](https://github.com/akibh-dev/my-companion/actions/workflows/android.yml)
[![Latest release](https://img.shields.io/github/v/release/akibh-dev/my-companion?label=release&color=black)](https://github.com/akibh-dev/my-companion/releases/latest)
![Android 16](https://img.shields.io/badge/Android-16%20·%20API%2036-black?logo=android)
![Kotlin](https://img.shields.io/badge/Kotlin-2.2-black?logo=kotlin)
![Jetpack Compose](https://img.shields.io/badge/Jetpack%20Compose-Material%203-black?logo=jetpackcompose)

<sub><b>Get started</b> in four screens: what Buddy is · one switch pauses everything · permissions only when needed · your data never leaves the phone</sub>

</div>

---

Buddy is a personal Android app for one phone, the **Nothing CMF Phone 1 on Android 16**. It brings back
things that usually sit behind paid apps: background YouTube, reminders with a call button, auto-replies,
rules by place and time, a Quran reader and a book library. They all share one monochrome, dot-matrix design.

<div align="center">
<table>
<tr>
<td align="center" width="170">🔔<br><b>Reminders</b><br>repeats, snooze, call</td>
<td align="center" width="170">🎵<br><b>Player</b><br>YouTube in the background</td>
<td align="center" width="170">📖<br><b>Quran</b><br>Madani & Indo-Pak</td>
<td align="center" width="170">📚<br><b>Library</b><br>PDF, EPUB, CBZ</td>
</tr>
<tr>
<td align="center">📍<br><b>Context rules</b><br>by time, place, Wi-Fi</td>
<td align="center">🗣️<br><b>Voice mode</b><br>notifications read aloud</td>
<td align="center">💬<br><b>Auto-reply</b><br>and missed-call SMS</td>
<td align="center">📞<br><b>People</b><br>one-tap WhatsApp calls</td>
</tr>
</table>
</div>

## 🏠 Home

<table>
<tr>
<td width="300" align="center"><img src="Docs/screenshots/home.png" width="260" alt="Home screen"></td>
<td>

Every feature in one place, with a single **Pause** switch that stops all automatic actions at once
(also a Quick Settings tile and a home-screen widget).

- Tiles turn black when a feature is active right now
- A heartbeat shows the background service is alive
- Bottom bar for the four everyday screens: Home, People, Reminders, Player
- Missing permissions show up as one card with a **Fix** button

</td>
</tr>
</table>

## 📞 People

<table>
<tr>
<td>

The people you call most, one tap from a **WhatsApp voice or video call**.

- Pick from phone contacts or type a number (local `0…` numbers get `+880`)
- Call handoff with permission recovery and a chat fallback
- Home-screen shortcuts for each person

</td>
<td width="300" align="center"><img src="Docs/screenshots/people.png" width="260" alt="People screen"></td>
</tr>
</table>

## 🔔 Reminders

<table>
<tr>
<td align="center"><img src="Docs/screenshots/reminders.png" width="260" alt="Reminders list"></td>
<td align="center"><img src="Docs/screenshots/reminder-new.png" width="260" alt="New reminder sheet"></td>
<td>

**Reminders that actually ring**, even after a reboot.

- Now, in 5/15/30 minutes or an hour, or at a picked date and time
- Repeat every day, on chosen days, every month or every few hours
- Custom sounds
- **Snooze / done / call** buttons on the notification
- Pause any reminder

</td>
</tr>
</table>

## 🎵 Player

<table>
<tr>
<td width="300" align="center"><img src="Docs/screenshots/player.png" width="260" alt="Player, light"></td>
<td>

**YouTube audio in the background**, with the screen off.

- Share a video from the YouTube app to Buddy, or paste a link
- Notification and lock-screen controls (Media3 `MediaSession`)
- Queue, shuffle and repeat, playlists, listening history
- Built on NewPipeExtractor + ExoPlayer, with no Google account

</td>
<td width="300" align="center"><img src="Docs/screenshots/player-dark.png" width="260" alt="Player, dark"></td>
</tr>
</table>

## 📖 Quran

<table>
<tr>
<td align="center"><img src="Docs/screenshots/quran-home.png" width="200" alt="Quran home: continue reading, khatm goal, surah list"><br>Continue, goal, surahs</td>
<td align="center"><img src="Docs/screenshots/quran-madani.png" width="200" alt="Madani page"><br>Madani page</td>
<td align="center"><img src="Docs/screenshots/quran-indopak.png" width="200" alt="Indo-Pak page"><br>Indo-Pak page</td>
<td align="center"><img src="Docs/screenshots/quran-ayahs.png" width="200" alt="Ayah list"><br>Ayah list</td>
</tr>
</table>

Arabic only, fully offline. **Madani pages in the exact King Fahd page fonts** and **Indo-Pak 15-line pages**,
plus an ayah list, search with or without harakat, go to surah / ayah / page / juz, bookmarks, a **khatm goal**
that counts the pages you read, a daily reminder, a widget and a tile.

## 📚 Library

<table>
<tr>
<td align="center"><img src="Docs/screenshots/library.png" width="260" alt="Library shelf"></td>
<td align="center"><img src="Docs/screenshots/reader.png" width="260" alt="EPUB reader"></td>
<td>

**PDF, EPUB and CBZ** books from Downloads, linked rather than copied.

- Your place is remembered in every book
- Search inside, bookmarks, contents
- Shelves and tags; To read / Reading / Finished
- Reading time with a daily goal and a streak
- Reader built on Readium

</td>
</tr>
</table>

## 📍 Context rules

<table>
<tr>
<td>

Change the phone's settings by **where you are and what's happening**.

- **When**: time of day, a place (picked on Google Maps), charging, a Bluetooth device, a Wi-Fi network, the app in use
- **Then**: sound mode, Do Not Disturb, volume, brightness, Wi-Fi/Bluetooth prompts
- The top rule wins; settings go back when the rule stops applying
- A history shows what changed and why

</td>
<td width="300" align="center"><img src="Docs/screenshots/context-rules.png" width="260" alt="Context rules"></td>
</tr>
</table>

## 🗣️ Voice mode & 💬 Auto-reply

<table>
<tr>
<td align="center"><img src="Docs/screenshots/voice-mode.png" width="260" alt="Voice mode"></td>
<td align="center"><img src="Docs/screenshots/auto-reply.png" width="260" alt="Auto-reply"></td>
</tr>
<tr>
<td valign="top">

**Reads notifications aloud** from any app, only with headphones or in the car if you like. Mute apps, add block
rules, and hear **Banglish turned into Bangla offline** (lexicon + IndicXlit on ONNX Runtime).

</td>
<td valign="top">

**Replies for you** in WhatsApp, Messenger, Signal, Telegram and Messages when you're busy, driving or on
Do Not Disturb, with `{name}`, `{app}` and `{until}` in the text. Can also **text back after a missed call**.

</td>
</tr>
</table>

## 🌗 Light and dark

<div align="center">
<img src="Docs/screenshots/light-dark.png" alt="Home and Quran in light and dark mode">
</div>

Every screen follows the approved monochrome "dotted" design ([Docs/design](Docs/design/approved-monochrome-ui.md)):
dot-matrix titles, the Inter typeface, black and white with a single red accent. It follows the phone's light or
dark setting.

<table>
<tr>
<td align="center"><img src="Docs/screenshots/onboard-1-dark.png" width="180" alt="Get started, dark"></td>
<td align="center"><img src="Docs/screenshots/library-dark.png" width="180" alt="Library, dark"></td>
<td align="center"><img src="Docs/screenshots/settings.png" width="180" alt="Settings"></td>
</tr>
</table>

Also: keep screen on outdoors, a quick-actions widget, data export and settings backup, a permissions & health
screen and an on-device log.

## 📥 Install

1. Download the signed APK from the [**latest release**](https://github.com/akibh-dev/my-companion/releases/latest).
2. Open it on the phone and allow installing from your browser or file manager.
3. Follow the get-started screens. Each feature asks for its permissions only when you turn it on.

> [!NOTE]
> Built for one phone and not on the Play Store: Android 16 (API 36), `arm64-v8a` only.

## 🏗 Architecture

MVVM + Clean Architecture across feature modules. Optional or fragile parts (AI models, chat-app adapters)
sit in their own modules behind interfaces.

```
┌─────────────────────────────────────────┐
│           PRESENTATION (Compose)        │
│  ViewModels │ UI State │ Navigation     │
└──────────────────┬──────────────────────┘
                   ▼
┌─────────────────────────────────────────┐
│              DOMAIN (Pure Kotlin)       │
│  Entities │ Repository Interfaces       │
│  Use Cases │ Business Logic             │
└──────────────────┬──────────────────────┘
                   ▲
┌─────────────────────────────────────────┐
│                 DATA                    │
│  Repository Impl │ Room │ DataStore     │
│  Media3 │ NewPipe │ WorkManager │ ONNX  │
└─────────────────────────────────────────┘
```

**Stack**: Kotlin 2.2 · Jetpack Compose + Material 3 · Hilt · Room · DataStore · Media3 (ExoPlayer) ·
NewPipeExtractor · Readium · ONNX Runtime · Google Maps Compose · Coroutines/Flow · WorkManager

<details>
<summary><b>Modules</b></summary>

| Module | What it holds |
|---|---|
| `app` | Shell, navigation, People, Reminders, Player, export, widget, tiles |
| `core` | Log, heartbeat, settings, foreground `ServiceHost`, reconciler |
| `ai-api` / `ai-models` | AI interfaces; IndicXlit transliterator, Banglish lexicon, placeholder models |
| `adapters-messaging` | Notification listener and chat-app adapters |
| `feature-context` | Context rules, places (Google Maps + search), keep screen on outdoors |
| `feature-autoreply` | Auto-reply and missed-call SMS |
| `feature-voice` | Voice mode |
| `feature-quran` | Quran reader: pages, ayah list, search, bookmarks, khatm goal |
| `feature-library` | Book library: linked PDF/EPUB/CBZ files, Readium reader, shelves, reading stats |
| `design` | The monochrome dotted theme, `DotText` and `DotIcon`, shared by all screens |

</details>

## 🚀 Build from source

<details>
<summary><b>Prerequisites, build and tests</b></summary>

### Prerequisites
- JDK 17 or 21 for Gradle (JDK 25 doesn't work with Gradle 8.14); unit tests use JDK 21, which Gradle downloads itself
- Android SDK 36 (Android Studio, or the command-line tools with `platforms;android-36` and `platform-tools`)
- Python 3, to fetch the transliteration models and build the Quran data
- Optional: `MAPS_API_KEY=…` in `local.properties` for the place picker ([Docs/20-google-maps.md](Docs/20-google-maps.md))

### Build
```bash
git clone https://github.com/akibh-dev/my-companion.git
cd my-companion
python3 tools/banglish/fetch_models.py
pip install -r tools/quran/requirements.txt
python3 tools/quran/fetch_sources.py   # Quran text, layouts and fonts (~210 MB, pinned)
python3 tools/quran/build_quran_db.py  # builds feature-quran/src/main/assets/quran
./gradlew assembleDebug                # add -Pabis=x86_64 for an emulator
```

With the phone connected (USB or wireless debugging): `./gradlew installDebug`.

### Tests
```bash
# Full check, same as CI (use --max-workers=3 on <= 16 GB RAM)
./gradlew ktlintCheck testDebugUnitTest lintDebug assembleDebug --continue

# Instrumented tests on the phone, keeping the app's data.
# Never use `./gradlew connectedAndroidTest`: it uninstalls the app afterwards and deletes its data.
./gradlew assembleDebug assembleDebugAndroidTest
adb install -r app/build/outputs/apk/debug/app-debug.apk
adb install -r app/build/outputs/apk/androidTest/debug/app-debug-androidTest.apk
adb shell am instrument -w dev.akibh.mycompanion.test/androidx.test.runner.AndroidJUnitRunner
```

About 1,500 unit, Robolectric and Compose UI tests run in CI on every push.

</details>

## 🎯 Status

- [x] People, Reminders, Player, context rules, auto-reply, voice mode, keep screen on outdoors, widget, export
- [x] Monochrome dotted UI, light and dark
- [x] Offline Banglish → Bangla for voice mode
- [x] Quran reader, Madani and Indo-Pak ([Plan 21](Docs/21-quran-plan.md))
- [x] Book library: PDF, EPUB and CBZ ([Plan 22](Docs/22-library-plan.md))
- [x] Signed releases on GitHub ([1.1.1](Docs/releases/1.1.1.md))
- [ ] **Plan 19** hardening: performance and the rest of section 5
- [ ] **Plan 18** baseline profile

## 📚 Documentation

This project is also a learning vehicle; every decision and lesson is written down.
**Start with the [learning path](Docs/learning/README.md)**, or browse:

| | |
|---|---|
| [Docs index](Docs/00-index.md) | Everything in `Docs/` |
| [Decisions](Docs/decisions.md) | Every decision so far, and why |
| [Implementation guide](Docs/implementation-guide.md) | Conventions, pitfalls, where to add code |
| [Architecture](Docs/architecture/) | Architecture Decision Records (ADRs) |
| [Testing](Docs/04-testing.md) | Test layers, tools and patterns |
| [Release notes](Docs/releases/) | What changed in each version |
| [AGENTS.md](AGENTS.md) | Stack, modules and commands for coding agents |

---

*Personal project, not for Play Store distribution. Screenshots come from an emulator with demo data:
fictional contacts, the public-domain* Alice's Adventures in Wonderland *(Project Gutenberg) and Blender's
open-licence* Big Buck Bunny.
