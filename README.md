# Token Calculator

A small, model-agnostic LLM token estimator with a browser interface and a Python backend. It estimates tokens using roughly one token per four characters; it does not use any model-specific tokenizer.

## Features

- Live character, word, and estimated-token counts
- Python calculates the counts and serves the webpage
- Optional command-line mode
- No third-party Python packages or API key required

## Requirements

- Python 3.7 or newer
- A modern web browser

## Run the web app

Open a terminal in this project folder and run:

```powershell
python tokencalculator.py
```

Open [http://127.0.0.1:8000](http://127.0.0.1:8000) in your browser. Press `Ctrl+C` in the terminal to stop the server.

The server listens only on your own computer. The text you enter is sent to this local Python server to calculate the counts.

## Run the command-line version

```powershell
python tokencalculator.py --cli
```

## How the estimate works

The estimate is `ceil(number of characters / 4)`. It is only a rough guide: token counts vary by model, tokenizer, and text. For an exact count, use the tokenizer or token-counting API for the specific model you plan to use.



- `tokencalculator.py` — estimates counts and runs the local web server
- `index.html` — browser interface
