from __future__ import annotations
from pathlib import Path
import re


SCRIPT_DIR = Path(__file__).parent
TOGGLE_DATA_FILE = SCRIPT_DIR / "toggle_data.tx"
ROOT = SCRIPT_DIR / "common"
if not ROOT.is_dir():
	print(f"[error] Not a directory: {ROOT}")
	quit(1)


HEADER = (
	b'inline_script = {\n'
	b'  script = bpv_merger_of_rules/toggled_code\n'
	b'  code = "\n'
)

FOOTER = (
	b'\n\n'
	b'  "\n'
	b'  toggle = %s\n'
	b'}'
)

HEADER_RE = re.compile(
	rb'inline_script\s*=\s*\{\r?\n'
	rb'\s*script\s*=\s*bpv_merger_of_rules/toggled_code\r?\n'
	rb'\s*code\s*=\s*"\r?\n'
)

FOOTER_RE = re.compile(
	rb'\r?\n\s*"\r?\n'
	rb'\s*toggle\s*=\s*([^/r/n]*)\r?\n'
	rb'\s*\}\s*\Z'
)
