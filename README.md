# Jarvis Voice Assistant

A small Python voice assistant that listens for the wake word “Jarvis”, recognizes spoken commands, and responds aloud. It can open a few popular websites and open song links from a local music library.

## Features

- Listens for the wake word “Jarvis” using your microphone.
- Uses Google Speech Recognition to recognize the wake word and the command that follows it. An internet connection is required.
- Answers general questions aloud using the Google Gemini API (`google-genai`) with automatic fallback models.
- Replies with spoken audio using `pyttsx3`.
- Opens Google, YouTube, Facebook, or LinkedIn in your web browser.
- Opens songs using links stored in `musicLibrary.py`.

## Project structure

```text
MEGA PROJECT JARVIS/
├── main.py
├── musicLibrary.py       # Dictionary of song names and links
├── requirements.txt
└── README.md
```

The `.venv/` folder is created during setup and contains the project's virtual environment. It does not need to be added to source control.

### Create the music library

`main.py` expects `musicLibrary.py` to define a dictionary named `music`. Add the file beside `main.py`, for example:

```python
music = {
    "song_name": "https://example.com/song",
}
```

Replace the example URL with a link you want your browser to open. The song name is the key used in a voice command; use a single word because the current command handler looks up the second word after “play.”

## Setup

These commands use PowerShell on Windows. Run them from the project folder:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

Set your Gemini API key in PowerShell:

```powershell
$env:GEMINI_API_KEY="your_api_key_here"
```

If PowerShell blocks activation, you can invoke the environment's Python directly instead:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

Make sure a working microphone and speakers/headphones are connected. Speech recognition needs an internet connection. If installing `PyAudio` fails, check that your Python version and operating system are supported by the pinned package version in `requirements.txt`.

## Run Jarvis

With the virtual environment activated, start the assistant:

```powershell
python main.py
```

Jarvis will announce that it is initializing and then listen. Say **“Jarvis”**; after it responds, say a command.

## Example commands

| Say | What happens |
| --- | --- |
| “Jarvis” then “open Google” | Opens Google in your browser |
| “Jarvis” then “open YouTube” | Opens YouTube in your browser |
| “Jarvis” then “open Facebook” | Opens Facebook in your browser |
| “Jarvis” then “open LinkedIn” | Opens LinkedIn in your browser |
| “Jarvis” then “play song_name” | Opens the link for `song_name` from `musicLibrary.py` |
| “Jarvis” then “What is RAM?” | Answers the general question with a concise spoken AI response |

Use a key that exists in `musicLibrary.music` for the play command. Website names and song keys need to be recognized correctly by speech recognition.
