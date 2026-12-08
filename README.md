# Google Selenium title check

This project contains `confest.py`, a small Selenium script that searches Google for **Python Selenium** and prints the resulting page title.

## Requirements

- Python
- Google Chrome installed
- The Selenium Python package

Selenium Manager can locate or manage the browser driver when supported by the installed Selenium version.

## Setup and run (Windows PowerShell)

Create a virtual environment and install Selenium:

```powershell
python -m venv venv
.\venv\Scripts\python.exe -m pip install selenium
```

Run the script directly with the virtual environment's interpreter:

```powershell
.\venv\Scripts\python.exe .\confest.py
```

This avoids needing to activate the environment in PowerShell.

## Behavior

The script opens Google Chrome, submits the query, waits for search results, and prints the page title. It uses explicit waits and attempts to close the browser whether the search succeeds or fails.

If Google presents a recognized automated-traffic challenge, the script reports it instead of treating the page as search results. Handled Selenium, cleanup, and challenge errors are written to standard error, and the script exits with status `1`; a successful search and browser cleanup exit with status `0`.

Google can change its page structure and challenge wording. If that happens, the result selector or challenge markers in `confest.py` may need updating. The script has not been validated against every Google locale or live challenge variant.
