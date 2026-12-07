import hashlib
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BLOCKED_HASHES = frozenset(['78a1ea37454c2c7fe0c4138d259c14a756d925c684076b6c4ac47a3a3fdde774', 'c293b579ae55f6fff76edf2fd7066b6d79f383eace94fc5e8fd732518b4ba599', 'fce538da712c98fd6a5a3fa6b79b72d8e1ecbf304d9e06e8d854b6f40f00c7d6'])


def test_zero_external_cdn_dependencies() -> None:
    html = (ROOT / "index.html").read_text(encoding="utf-8")
    external_urls = re.findall(r'(?:src|href)=["\'](https?://[^"\']+)["\']', html, flags=re.I)
    assert external_urls == [], f"External CDN URLs found: {external_urls}"


def test_backup_controls_and_pwa_manifest_present() -> None:
    html = (ROOT / "index.html").read_text(encoding="utf-8")
    assert "btnExportJson" in html
    assert "inputImportJson" in html
    manifest = json.loads((ROOT / "manifest.webmanifest").read_text(encoding="utf-8"))
    assert manifest["short_name"] == "Workout55"


def test_neutral_preset_defaults() -> None:
    html = (ROOT / "index.html").read_text(encoding="utf-8")
    assert "weight:75.0" in html
    assert "weightLog:[]" in html
    for tok in re.findall(r"[A-Za-z]+:\d+|\d+\.\d+", html):
        assert hashlib.sha256(tok.encode("utf-8")).hexdigest() not in BLOCKED_HASHES
