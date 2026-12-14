import sys
import os
from .interceptor import run_script


def main():
    args = sys.argv[1:]
    if not args:
        print("Usage: explaintrace <script.py> [args...]")
        sys.exit(1)

    script_path = args[0]
    script_args = args[1:]

    if not os.path.isfile(script_path):
        print(f"ExplainTrace Error: Could not find file '{script_path}'")
        sys.exit(1)

    run_script(script_path, script_args)
