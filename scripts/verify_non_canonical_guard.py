from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent


def main() -> None:
    pyproject = (ROOT / "pyproject.toml").read_text(encoding="utf-8")
    if not re.search(r'^name = "dbshield-defense-mirror"$', pyproject, re.MULTILINE):
        raise SystemExit(
            'Non-canonical mirror pyproject.toml must keep name = "dbshield-defense-mirror"'
        )
    if '"dbshield-defense>=' not in pyproject:
        raise SystemExit(
            "Non-canonical mirror pyproject.toml must depend on canonical dbshield-defense"
        )
    if not re.search(
        r'^Repository = "https://github\.com/RitualDev-Lab/DBShield"$',
        pyproject,
        re.MULTILINE,
    ):
        raise SystemExit(
            'Non-canonical mirror pyproject.toml must point Repository to RitualDev-Lab/DBShield'
        )

    publish_wf = (ROOT / ".github" / "workflows" / "publish-pypi.yml").read_text(
        encoding="utf-8"
    )
    if "gh-action-pypi-publish" in publish_wf or "id-token: write" in publish_wf:
        raise SystemExit(
            "Non-canonical mirror repository must not define PyPI publish credentials or upload steps"
        )

    print("Verified non-canonical mirror ownership guard for dbshield-python")


if __name__ == "__main__":
    main()
