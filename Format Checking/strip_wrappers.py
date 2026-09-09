"""Strip merger inline_script wrappers and save toggle data to toggle_data.txt."""

from wrappers import *


def strip_wrappers(raw: bytes) -> tuple[bytes, str | None, bool]:
	raw, changed = HEADER_RE.subn(b'', raw, 1)

	toggle = None
	footer_match = FOOTER_RE.search(raw)
	if footer_match:
		toggle = footer_match.group(1).decode().strip()
		raw = raw[: footer_match.start()]
		if not changed:
			changed = True
			print("[debug] Footer stripped, header not found.")
	elif changed:
		print("[debug] Header stripped, footer not found.")

	return raw, toggle, bool(changed)


def process_file(path: Path) -> tuple[bool, str | None]:
	try:
		raw = path.read_bytes()
	except OSError as exc:
		print(f"[error] {path}: {exc}")
		return False, None

	stripped, toggle, changed = strip_wrappers(raw)
	if changed:
		try:
			path.write_bytes(stripped)
		except OSError as exc:
			print(f"[error] {path}: {exc}")
			return False, None

	return changed, toggle


def main() -> int:
	changed_count = 0
	scanned_count = 0
	toggle_data = []

	for path in ROOT.rglob("*"):
		if not path.is_file():
			continue
		scanned_count += 1
		changed, toggle = process_file(path)
		if changed:
			changed_count += 1
			print(f"[updated] {path}")
			toggle_data.append(f"{path.relative_to(ROOT)} = {toggle}")

	try:
		TOGGLE_DATA_FILE.write_text("\n".join(toggle_data))
	except OSError as exc:
		print(f"[error] {TOGGLE_DATA_FILE}: {exc}")
		return 1

	print(f"[saved] {TOGGLE_DATA_FILE}")
	print(f"Done. Scanned {scanned_count} file(s), updated {changed_count} file(s).")
	return 0


if __name__ == "__main__":
	raise SystemExit(main())
