# Audio Lookup Widget

Desktop app that identifies MP3 files in a folder and renames them to `Artist - Title.mp3`.

It's SAAS that uses Toga for UI rather then a Web Browser.

NOTE: This aplication was created for personal use and tested with up to 20 files at a time. It probabluy has bugs since testig for usecases was limited.

(There will be upgrade for .WAV format soon!)


Pick a folder, review the files in it, then look each `.mp3` up with [ShazamIO](https://github.com/shazamio/ShazamIO). Files that cannot be identified are left unchanged. `/` in an artist or title is replaced with `-` so the new name is a valid filename.

/src/app/downloads folder contains 2 files to test with.

## Requirements

- Python 3.11 or newer
- A network connection while looking up tracks

## Run

From `src/app`, with the project virtual environment:

```bash
cd src/app
./.venv/bin/python app.py
```

To create that environment yourself:

```bash
cd src/app
python3 -m venv .venv
source .venv/bin/activate
pip install toga shazamio
python app.py
```

On Windows, activate the environment with `.venv\Scripts\activate` instead of `source`.

`rename_audio.py` can also be run on its own. It looks up every `.mp3` in the `downloads` folder next to the script:

```bash
cd src/app
./.venv/bin/python rename_audio.py
```

## Package

[Briefcase](https://briefcase.beeware.org/) configuration for macOS and Windows is in `pyproject.toml`. The packaged app code is `src/audiorenameservice`.

```bash
pip install briefcase

briefcase create macOS
briefcase build macOS
briefcase package macOS
```

Build the Windows app on Windows:

```bash
briefcase create windows
briefcase build windows
briefcase package windows
```

## Project layout

```
pyproject.toml                  Briefcase config for macOS and Windows
src/app/app.py                  Window used during development
src/app/rename_audio.py         Shazam lookup and rename
src/audiorenameservice/         Code copied into the packaged app
```

## License

MIT
