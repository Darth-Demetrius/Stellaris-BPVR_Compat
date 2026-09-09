"""Re-add merger inline_script wrappers using toggle_data.txt."""

from wrappers import *


def read_toggle_data() -> list[tuple[str, str]]:
	entries = []
	for line in TOGGLE_DATA_FILE.read_text().splitlines():
		filename, _, toggle = line.partition(" = ")
		if not filename or not toggle:
			continue
		entries.append((filename.strip(), toggle.strip()))
	return entries


def add_wrapper(path: Path, toggle: str) -> bool:
	raw = path.read_bytes()

	if HEADER_RE.match(raw):
		return False

	path.write_bytes(
		HEADER
		+ raw.strip()
		+ FOOTER % toggle.encode("utf-8")
	)
	return True


def main() -> int:
	if not TOGGLE_DATA_FILE.is_file():
		print(f"[error] Missing toggle data file: {TOGGLE_DATA_FILE}")
		return 1

	entries = read_toggle_data()

	updated_count = 0
	for relative_name, toggle in entries:
		path = (ROOT / relative_name).resolve()
		if not path.is_file():
			print(f"[error] File not found: {relative_name}")
			continue
		try:
			changed = add_wrapper(path, toggle)
		except OSError as exc:
			print(f"[error] {relative_name}: {exc}")
			continue
		if changed:
			updated_count += 1
			print(f"[updated] {relative_name}")
		else:
			print(f"[skipped] Already wrapped: {relative_name}")

	print(f"Done. Processed {len(entries)} file(s), updated {updated_count} file(s).")
	return 0


if __name__ == "__main__":
	raise SystemExit(main())
