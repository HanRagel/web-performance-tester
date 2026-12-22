# Web Performance Tester

A Python script that measures website load times with Selenium and the browser's timing data.

## Features

- Tests 5 websites: python.org, wikipedia.org, github.com, google.com, stackoverflow.com
- Runs 10 measurements per site (50 in total)
- Uses a fresh browser session for each run, so cached files don't affect the results
- Retries failed measurements up to 3 times
- Calculates average, minimum and maximum load times
- Exports all results to `sonuclar.csv`

## How It Works

```
load time = domComplete - navigationStart
```

Both values are in milliseconds and come from `window.performance.timing`.

## Usage

Requires Python 3 and Google Chrome.

```bash
python -m venv venv
venv\Scripts\activate        # Linux/macOS: source venv/bin/activate
pip install -r requirements.txt
python performans_olc.py
```

## Sample Results

| Site | Average (ms) | Min (ms) | Max (ms) |
|---|---|---|---|
| python.org | 3110 | 2718 | 4767 |
| wikipedia.org | 2076 | 1716 | 2996 |
| github.com | 3243 | 2998 | 4309 |
| google.com | 1882 | 1679 | 2686 |
| stackoverflow.com | 2514 | 2387 | 2977 |

Results vary with network conditions and hardware.
