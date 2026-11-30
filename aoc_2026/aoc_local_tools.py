from pathlib import Path


def parse_data(data_path: str | Path) -> list[str]:
    return Path(data_path).read_text(encoding="utf-8").splitlines()
