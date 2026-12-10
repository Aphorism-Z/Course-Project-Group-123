from hashlib import sha256
from pathlib import Path
from tempfile import NamedTemporaryFile
from urllib.parse import quote
from urllib.request import urlopen


RAW_DIR = Path(__file__).resolve().parents[1] / "data" / "raw"
ARCHIVE = (
    "https://raw.githubusercontent.com/Aphorism-Z/Course-Project-Group-123/"
    "fb13210da5ea41220ab453275fee3b94fe11954c/data/raw/"
)


def acquire(filename, expected_hash):
    destination = RAW_DIR / filename
    if destination.is_file() and sha256(destination.read_bytes()).hexdigest() == expected_hash:
        print(f"Verified {filename}")
        return

    with urlopen(ARCHIVE + quote(filename), timeout=60) as response:
        contents = response.read()
    if sha256(contents).hexdigest() != expected_hash:
        raise ValueError(f"SHA-256 mismatch for the archived copy of {filename}")

    with NamedTemporaryFile(dir=RAW_DIR, delete=False) as temporary_file:
        temporary_path = Path(temporary_file.name)
    try:
        temporary_path.write_bytes(contents)
        temporary_path.replace(destination)
    finally:
        temporary_path.unlink(missing_ok=True)
    print(f"Downloaded and verified {filename}")


def main():
    manifest = RAW_DIR / "CHECKSUMS.sha256"
    for line in manifest.read_text(encoding="utf-8").splitlines():
        if line.strip():
            expected_hash, filename = line.split(maxsplit=1)
            acquire(filename.removeprefix("*"), expected_hash.lower())


if __name__ == "__main__":
    main()
