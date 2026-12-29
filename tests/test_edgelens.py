"""Smoke test verifying EdgeLens static bundle has zero backend API dependencies."""

from __future__ import annotations

from pathlib import Path


def test_edgelens_static_bundle():
    html = (Path(__file__).resolve().parent.parent / "index.html").read_text(encoding="utf-8")
    assert "EdgeLens" in html
    assert "applyVisionAnalysis" in html
    assert "searchLocal" in html
    assert "fetch(" not in html
