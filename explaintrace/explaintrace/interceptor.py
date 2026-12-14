import sys
import traceback
import runpy
import linecache
from .rules import explain_exception

def handle_crash(exc_type, exc_value, exc_tb):
    traceback.print_exception(exc_type, exc_value, exc_tb)
    last_frame = None
    for frame, lineno in traceback.walk_tb(exc_tb):
        last_frame = (frame, lineno)
    if last_frame != None:
        frame = last_frame[0]
        lineno = last_frame[1]
        local_vars = frame.f_locals
        filename = frame.f_code.co_filename
        code_line = linecache.getline(filename, lineno).strip()
        explanation = explain_exception(exc_type, exc_value, local_vars, code_line)
        print("=" * 60)
        print("EXPLAINTRACE DIAGNOSIS")
        print(filename)
        print(lineno)
        print("=" * 60)
        print(explanation)
        print("=" * 60)
def install_hook():
    sys.excepthook = handle_crash
def run_script(script_path, script_args):
    install_hook()
    sys.argv = [script_path] + script_args
    runpy.run_path(script_path, run_name="__main__")
