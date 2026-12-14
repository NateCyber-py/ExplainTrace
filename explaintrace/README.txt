ExplainTrace

100% offline Python error translator with live variable inspection.
ExplainTrace intercepts unhandled Python crashes, reads the actual values of your variables from memory at the exact millisecond the script broke, and translates confusing tracebacks into plain English—without uploading your code to any AI or external server.

Why ExplainTrace?

• 100% Offline & Private: Your code and variables never leave your machine. No API keys, no telemetry, no cloud uploads.
• Live Memory Inspection: Doesn't just guess from error text—inspects frame.f_locals at the crash site to show you what your variables actually held.
• Zero Dependencies: Uses only the Python standard library. Won't bloat your virtual environments.

Installation

Install directly from GitHub:
bash
pip install git+https://github.com/YOUR_USERNAME/explaintrace.git
Use code with caution.
Or install locally in editable mode:
bash
git clone https://github.com/YOUR_USERNAME/explaintrace.git
cd explaintrace
pip install -e .
Use code with caution.

pip install "https://github.com/NateCyber-py/explaintrace/archive/refs/heads/main.zip#subdirectory=explaintrace"


Usage


1. CLI Mode

Run any Python script through explaintrace:
bash
explaintrace your_script.py
Use code with caution.

2. Import Mode

Add one line at the top of any project (web server, game, or script) to enable automatic crash translation:
python
import explaintrace
Use code with caution.

Example Output

When a script crashes on a missing dictionary key:
python
user_profile = {"username": "alex", "role": "admin"}
print(user_profile["email"])
Use code with caution.
ExplainTrace appends a clear diagnosis below the standard traceback:
text
============================================================
EXPLAINTRACE DIAGNOSIS
app.py
2
============================================================
Dictionary key 'email' is missing. Available dictionary keys: {'user_profile': ['username', 'role']}
============================================================
Use code with caution.

License

Unlicense 
