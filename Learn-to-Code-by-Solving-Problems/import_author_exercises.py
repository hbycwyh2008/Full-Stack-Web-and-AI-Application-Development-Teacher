"""Create local author-code companion notebooks from a separately obtained v1.3 ZIP.
Usage: python import_author_exercises.py ltc_code.zip /path/outside/repository
Requires nbformat. Do not commit the generated author's code without confirming rights.
"""
from pathlib import Path
import re, sys, zipfile, hashlib, json
import nbformat as nb

# Each space-separated entry is one numbered exercise. Comma-separated files are
# alternate solutions; '+' in Chapter 6 exercise 6 denotes two revisit problems.
MAP = {
1: "wc16c1j1 wc15c2j1 ccc13j1 wc17c1j2 wc18c3j1",
2: "ccc06j1 ccc15j1 ccc15j2 dmopc16c1p0 ccc07j1",
3: "wc17c3j3 coci18c3p1,coci18c3p1_matchstring ccc11s1 ccc11s2 coci12c5p1 coci13c3p1 coci18c4p1",
4: "ccc20j2 coci08c1p2 ccc02j2 ecoo13r1p1,ecoo13r1p1_alternate ecoo15r1p1 ccc19j3_while,ccc19j3_for_range",
5: "ccc07j3 coci17c1p1,coci17c1p1_alternate coci18c2p1,coci18c2p1_streak ccc00s2 ecoo18r1p1 ecoo19r1p1 dmopc14c7p2 wac3p3 ecoo18r1p2 coci19c5p1 coci20c2p1 dmopc19c5p2",
6: "ccc13s1,ccc13s1_no_string ccc18j3 ecoo12r1p2 crci07p1 coci13c2p2 coci18c2p1+ccc00s2",
7: "mixing_milk why_did_the_cow_cross_the_road the_lost_cow cow_gymnastics bovine_genomics team_tic_tac_toe sleepy_cow_herding",
8: "crci06p1 dmopc19c5p1 coci15c2p1,coci15c2p1_alternate ccc06s2 dmopc19c3p1 coci14c2p2_dict,coci14c2p2_set,coci14c2p2_lists coci17c2p2",
9: "shell_game diamond_collector,diamond_collector_slower coci20c1p1 ccc09j2 ecoo16r1p2 cco96p2 where_am_i angry_cows counting_haybales crci06p3,crci06p3_slow",
10: "dmopc17c1p1 coci10c1p2,coci10c1p2_n3 coci19c4p1 dmopc20c1p2 avocadotrees coci11c5p2 wac6p2 ioi98p3",
}
def main(archive, output):
    root = Path(__file__).resolve().parent
    output = Path(output).resolve()
    if output == root or root in output.parents or root.parent == output or root.parent in output.parents:
        raise ValueError("Select an output directory outside the repository.")
    output.mkdir(parents=True, exist_ok=True)
    records = []
    with zipfile.ZipFile(archive) as z:
        for ch, group in MAP.items():
            chapter = f"Chapter_{ch:02d}"
            original = nb.read(root / chapter / "Chapter_Exercises.ipynb", as_version=4)
            titles = {}
            for cell in original.cells:
                if cell.cell_type == "markdown":
                    m = re.search(r"(?m)^## Exercise (\d+) [—-] (.+)$", cell.source)
                    if m:
                        titles[int(m[1])] = m[2]
            cells = [nb.v4.new_markdown_cell(
                f"# Chapter {ch:02d} — Author exercise code (local companion)\n\n"
                "Daniel Zingaro, Learn to Code by Solving Problems. "
                "Original source supplied separately by the teacher. "
                "No official judge acceptance claimed. Preserve author attribution."
            )]
            for i, exercise in enumerate(group.split(), 1):
                title = titles.get(i, f"Exercise {i}")
                cells.append(nb.v4.new_markdown_cell(f"## Exercise {i:02d} — {title}"))
                for v, stem in enumerate(re.split("[,+]", exercise), 1):
                    path = f"ch{ch}/{stem}.py"
                    raw = z.read(path)
                    source = raw.decode("utf-8").replace("\r\n", "\n")
                    compile(source, path, "exec")
                    cells.append(nb.v4.new_markdown_cell(
                        f"### {'Revisit subproblem' if '+' in exercise else 'Author implementation'} {v}: `{path}`\n\n"
                        "Run separately with valid input (or provide the original .in file for file-based exercises)."
                    ))
                    cells.append(nb.v4.new_code_cell(source))
                    records.append({"chapter": ch, "exercise": i, "source": path,
                                    "sha256": hashlib.sha256(raw).hexdigest()})
            result = nb.v4.new_notebook(cells=cells, metadata={
                "kernelspec": {"display_name":"Python 3","language":"python","name":"python3"}})
            nb.validate(result)
            target = output / chapter
            target.mkdir(exist_ok=True)
            nb.write(result, target / "Author_Exercise_Solutions.ipynb")
    assert len(records) == 86 and len({(r["chapter"],r["exercise"]) for r in records}) == 73
    (output / "author_source_manifest.json").write_text(json.dumps(records,indent=2),encoding="utf-8")
    print("Created 10 local companions: 73 exercises, 86 compiled source implementations.")
if __name__ == "__main__":
    if len(sys.argv) != 3:
        raise SystemExit(__doc__)
    main(*sys.argv[1:])
