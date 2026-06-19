from pathlib import Path

from repostar.audit import audit


def test_audit_scores_readme_and_license(tmp_path: Path):
    (tmp_path / "README.md").write_text("# Demo", encoding="utf-8")
    (tmp_path / "LICENSE").write_text("MIT", encoding="utf-8")
    result = audit(tmp_path)
    assert result.score >= 25
    assert "README" in result.present
    assert "License" in result.present


def test_audit_detects_package_cli(tmp_path: Path):
    package = tmp_path / "demo"
    package.mkdir()
    (package / "cli.py").write_text("def main(): pass", encoding="utf-8")
    result = audit(tmp_path)
    assert "CLI or app entrypoint" in result.present
