# reddit-qa-frequent-features

Procedural script to simulate a Reddit user browsing the homepage, commenting, and occasionally posting.

## Setup

```bash
pip install -r requirements.txt
playwright install chromium
```

## Config

Set `USERNAME` and `PASSWORD` at the top of `main.py` before running.

## Run

```bash
python main.py
```

Logs in, opens a random post, leaves a short comment, and has a 30% chance of submitting a test post to r/test.
