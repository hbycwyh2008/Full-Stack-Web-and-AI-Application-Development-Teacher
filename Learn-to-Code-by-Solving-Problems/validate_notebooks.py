"""Validate the teacher handbook without submitting to an external judge."""
from pathlib import Path
import contextlib
import io
import json
import os
import re
import subprocess
import sys
import tempfile
import traceback
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parent

def as_text(value):
    return ''.join(value) if isinstance(value, list) else value

def inspect_notebook(path):
    import nbformat
    import cairosvg
    nb = nbformat.read(path, as_version=4)
    nbformat.validate(nb)
    diagrams = 0
    code_count = 0
    versions = 0
    namespace = {"__name__": "__main__"}
    output = io.StringIO()
    for i, cell in enumerate(nb.cells, 1):
        if cell.cell_type == "markdown":
            for rel in re.findall(r'!\[[^\]]*\]\((visuals/[^)]+\.svg)\)', as_text(cell.source)):
                svg_path = path.parent / rel
                svg = svg_path.read_text(encoding="utf-8")
                ET.fromstring(svg)
                png = cairosvg.svg2png(bytestring=svg.encode("utf-8"))
                assert png.startswith(b"\x89PNG\r\n\x1a\n")
                diagrams += 1
            continue
        if cell.cell_type != "code":
            continue
        source = as_text(cell.source)
        code_count += 1
        if re.match(r"^V\d+ = ", source):
            versions += 1
        try:
            compile(source, f"{path.name}:cell{i}", "exec")
            if "visual-aid" in cell.metadata.get("tags", []):
                outputs = [o for o in cell.outputs if "image/svg+xml" in o.get("data", {})]
                if len(outputs) != 1:
                    raise AssertionError("Expected one embedded SVG output")
                svg = as_text(outputs[0]["data"]["image/svg+xml"])
                ET.fromstring(svg)
                png = cairosvg.svg2png(bytestring=svg.encode("utf-8"))
                assert png.startswith(b"\x89PNG\r\n\x1a\n")
                diagrams += 1
                # Execute regeneration code as well; capture display without notebook frontend.
                from IPython.utils.capture import capture_output
                with capture_output(display=True):
                    exec(compile(source, f"{path.name}:cell{i}", "exec"), namespace)
            else:
                with contextlib.redirect_stdout(output):
                    exec(compile(source, f"{path.name}:cell{i}", "exec"), namespace)
        except Exception as exc:
            raise RuntimeError(f"cell {i}: {exc}") from exc
    cases = namespace.get("cases", [])
    if versions:
        assert len(namespace["versions"]) == versions
        assert cases, "Missing tests"
        # Explicitly rerun every pair, even if a notebook's test cell changes.
        for label, data, expected in cases:
            for version, source in namespace["versions"].items():
                actual = namespace["run"](source, data)
                if path.name.startswith("02_"):
                    import math
                    assert math.isclose(float(actual), float(expected), rel_tol=1e-12), (label, version, actual, expected)
                else:
                    assert actual == expected, (label, version, actual, expected)
    return {"versions": versions, "cases": len(cases), "checks": versions * len(cases),
            "diagrams": diagrams, "code_cells": code_count, "output": output.getvalue()[-300:]}

def main():
    if len(sys.argv) == 3 and sys.argv[1] == "--one":
        path = Path(sys.argv[2]).resolve()
        result = inspect_notebook(path)
        print(json.dumps(result, ensure_ascii=False))
        return
    paths = sorted(ROOT.glob("Chapter_*/*.ipynb"))
    print(f"Found {len(paths)} notebooks", flush=True)
    results = []
    for path in paths:
        try:
            with tempfile.TemporaryDirectory() as cwd:
                p = subprocess.run([sys.executable, str(Path(__file__).resolve()), "--one", str(path)],
                                   cwd=cwd, capture_output=True, text=True, timeout=90)
            if p.returncode:
                raise RuntimeError(p.stderr.strip() or p.stdout.strip())
            result = json.loads(p.stdout.strip().splitlines()[-1])
            result.update(path=str(path.relative_to(ROOT)), status="PASS")
            print(f"PASS {result['path']} | versions={result['versions']} cases={result['cases']} checks={result['checks']} SVGs={result['diagrams']}", flush=True)
        except Exception as exc:
            result = {"path": str(path.relative_to(ROOT)), "status": "FAIL", "error": str(exc)}
            print(f"FAIL {result['path']} | {exc}", flush=True)
        results.append(result)
    totals = {key: sum(r.get(key, 0) for r in results) for key in ("versions", "cases", "checks", "diagrams", "code_cells")}
    passed = sum(r["status"] == "PASS" for r in results)
    report = {"notebooks": len(paths), "passed": passed, "failed": len(paths)-passed, **totals, "results": results}
    print("SUMMARY " + json.dumps({k:v for k,v in report.items() if k!="results"}), flush=True)
    (ROOT / "validation_results.json").write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    sys.exit(0 if len(paths) == 35 and passed == len(paths) else 1)

if __name__ == "__main__":
    main()
