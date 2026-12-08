# AutoSkip – YouTube Music Controller

AutoSkip is a Python desktop application that automatically skips YouTube Music tracks after a user-defined duration.

It connects to Microsoft Edge through Playwright's remote debugging interface and monitors music playback. Once the configured time limit is reached, it moves to the next track.

<!-- Add a screenshot or GIF of the app here:
![AutoSkip screenshot](docs/screenshot.png)
-->

## Features

- Automatically skips songs after a specified duration.
- Customizable skip timer (default: 90 seconds).
- Connects to YouTube Music through Microsoft Edge.
- Detects playback status and elapsed time.
- Displays a countdown timer.
- Simple dark-themed desktop interface.
- Pause-aware monitoring: the countdown stops when playback is paused.

## Technologies Used

- Python 3.9 or newer
- CustomTkinter – Desktop GUI
- Playwright – Browser automation
- Microsoft Edge – Browser integration

## Project Structure

```text
AutoSkip/
│
├── main.py
├── requirements.txt
├── .gitignore
└── README.md
```

A `venv/` folder is created locally when you set up the virtual environment. It is listed in `.gitignore` and should not be committed.

## Installation and Setup

### 1. Clone the Repository

```bash
git clone <repository-url>
cd AutoSkip
```

Alternatively, download the project and open its folder in VS Code.

### 2. Create a Virtual Environment

```powershell
python -m venv venv
```

### 3. Activate the Virtual Environment

```powershell
venv\Scripts\activate
```

### 4. Install Dependencies

```powershell
pip install -r requirements.txt
```

The `requirements.txt` file contains:

```text
customtkinter
playwright
```

> **Note:** You do not need to run `playwright install`. AutoSkip attaches to your existing Edge browser instead of downloading one.

## Microsoft Edge Configuration

AutoSkip uses an existing Microsoft Edge session instead of launching an automated browser directly. This lets you sign in to Google normally before connecting the Python application.

### 1. Close Existing Edge Windows

Close all Microsoft Edge windows before launching the dedicated AutoSkip browser session.

### 2. Launch Edge With Remote Debugging

Run the following in PowerShell:

```powershell
& "C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe" --remote-debugging-port=9222 --user-data-dir="C:\AutoSkip\edge_profile" https://music.youtube.com
```

Edge is commonly installed in one of two locations. If the command above fails, try the other:

```text
C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe
C:\Program Files\Microsoft\Edge\Application\msedge.exe
```

**What does this command do?**

- `msedge.exe` launches Microsoft Edge.
- `--remote-debugging-port=9222` enables a debugging connection for Playwright.
- `--user-data-dir="C:\AutoSkip\edge_profile"` creates a separate browser profile for AutoSkip.
- `https://music.youtube.com` opens YouTube Music automatically.

> **Security note:** The debugging port lets any program on your computer control that Edge session. Use it only on a machine you trust, keep the separate AutoSkip profile (don't point it at your everyday profile), and close this Edge window when you're done.

### 3. Sign In to YouTube Music

Once Edge opens:

1. Sign in to your Google account.
2. Open YouTube Music.
3. Play a song.
4. Keep the Edge window running.

**Important:** Edge must be launched using the command above *before* starting the Python application. Normal Edge windows do not expose the debugging port.

## Running AutoSkip

Open a second terminal in VS Code while the dedicated Edge session is running, then:

```powershell
venv\Scripts\activate
python main.py
```

### Using the Application

1. Click **Connect YouTube Music**.
2. Set your preferred skip duration.
3. Click **Start AutoSkip**.
4. Play music in the connected Edge window.
5. AutoSkip skips to the next track once the configured duration is reached.

The default skip duration is 90 seconds. You can change it to any positive number of seconds.

## How It Works

1. The user launches Microsoft Edge with remote debugging enabled.
2. Playwright connects to the running Edge browser using the Chrome DevTools Protocol (CDP).
3. The application accesses the YouTube Music page.
4. JavaScript retrieves the current playback time and playback status from the media element.
5. Python continuously monitors the playback duration.
6. When the configured time limit is reached, Playwright clicks the YouTube Music Next button.
7. The next track starts automatically.

## Troubleshooting

| Problem | Things to try |
| --- | --- |
| **Connect YouTube Music** fails | Make sure Edge was started with the command above, and that all other Edge windows were closed first. |
| Edge doesn't open | Check the `msedge.exe` path (see the two common locations above). |
| Port 9222 already in use | Close any other debugging session, or change the port in both the Edge command and the app. |
| Skipping stops working | YouTube Music may have changed its page layout; the Next button selector might need updating. |
| `venv\Scripts\activate` is blocked | Run `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` in PowerShell, then try again. |

## Limitations

- Microsoft Edge must remain open while AutoSkip is running.
- An active internet connection is required.
- YouTube Music's interface and element selectors may change, potentially requiring code updates.
- The application controls YouTube Music through its browser interface rather than an official YouTube Music API.
- The application is designed for a single connected YouTube Music session.
- Currently tested on Windows only.

## Future Improvements

- Display the actual song title and artist.
- Add a visual playback progress bar.
- Add pause and resume controls.
- Add session statistics showing the number of skipped tracks.
- Improve the interface with a more modern design.
- Add configurable keyboard shortcuts.

## License

Add a license here (for example, MIT) and include a `LICENSE` file in the repository.

## Disclaimer

AutoSkip is an educational Python micro-project developed for learning desktop GUI development and browser automation. It is not affiliated with or endorsed by YouTube or Google.
