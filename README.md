# ExplainTrace

**Offline Python crash translator that reads live variables from memory.**

ExplainTrace catches unhandled Python exceptions, inspects active variables at the crash line, and prints a plain-English diagnosis—without sending your code to any AI or external server.

## Features
- **100% Offline:** No cloud uploads, API keys, or telemetry.
- **Live Memory Inspection:** Checks `frame.f_locals` at the exact failing line.
- **Zero Dependencies:** Uses only Python's built-in standard library.

## Install

From PyPI:
```bash
pip install explaintrace
```

From GitHub:
```bash
pip install "https://github.com"
```

## Usage

**CLI Mode:**
```bash
explaintrace my_script.py
```

**Import Mode:**
```python
import explaintrace
```

## Example

```python
config = {"host": "localhost", "port": 8080}
print(config["timeout"])
```

Output below the traceback:
```text
============================================================
EXPLAINTRACE DIAGNOSIS
server.py
2
============================================================
Dictionary key 'timeout' is missing. Available dictionary keys: {'config': ['host', 'port']}
============================================================
```

## License
Public domain under **The Unlicense**.
