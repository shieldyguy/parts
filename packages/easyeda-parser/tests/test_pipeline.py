"""file_part: the neutral pipeline, with the network stubbed out. The
fixture response stands in for EasyEDA; pcbparts.dev and the STEP
downloader are monkeypatched."""
from __future__ import annotations

import json
from pathlib import Path

import pytest
from conftest import FIXTURES_DIR

from easyeda_parser import pipeline


@pytest.fixture
def stubbed(monkeypatch, tmp_path):
    raw = json.loads((FIXTURES_DIR / "C2040_response.json").read_text(encoding="utf-8"))
    raw = raw["result"] if "result" in raw else raw
    monkeypatch.setattr(pipeline.cache_module, "fetch_component", lambda lcsc_id, fetch_fn, no_cache=False: raw)
    monkeypatch.setattr(pipeline.FileCache, "get", lambda self, key: None)
    monkeypatch.setattr(pipeline.FileCache, "put", lambda self, key, value: None)
    monkeypatch.setattr(pipeline.PcbPartsClient, "fetch_part",
                        lambda self, lcsc_id: {"manufacturer": "STMicroelectronics", "description": "MCU from pcbparts", "category": "Microcontrollers"})
    monkeypatch.setattr(pipeline.EasyEdaClient, "__enter__", lambda self: self)
    monkeypatch.setattr(pipeline.EasyEdaClient, "__exit__", lambda self, *a: None)
    step = tmp_path / "m.step"
    step.write_text("#1=CARTESIAN_POINT('',(0.,0.,-2.));\n#2=VERTEX_POINT('',#1);\n#3=CARTESIAN_POINT('',(4.,4.,3.));\n#4=VERTEX_POINT('',#3);\n")
    monkeypatch.setattr(pipeline.StepDownloader, "download", lambda self, lcsc_id, name, uuid, no_cache=False: step)
    return step


def test_file_part_enriches_downloads_and_seats(stubbed):
    filed = pipeline.file_part("C2040")
    c = filed.component
    assert filed.safe_name and filed.safe_name != "unnamed"
    assert c.manufacturer == "STMicroelectronics"
    assert c.model_3d is not None and c.model_3d.step_file_path == str(stubbed)
    assert c.model_3d.seated is True
    assert filed.notes == []


def test_file_part_no_3d_leaves_model_unseated(stubbed):
    filed = pipeline.file_part("C2040", no_3d=True)
    assert filed.component.model_3d is not None
    assert filed.component.model_3d.seated is False
    assert filed.component.model_3d.step_file_path is None


def test_file_part_notes_when_pcbparts_has_nothing(stubbed, monkeypatch):
    monkeypatch.setattr(pipeline.PcbPartsClient, "fetch_part", lambda self, lcsc_id: None)
    filed = pipeline.file_part("C2040", no_3d=True)
    assert any("pcbparts.dev had nothing" in n for n in filed.notes)
