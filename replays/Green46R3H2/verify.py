"""Replay the complete Green 46 R3.H2 proof using the accepted R1 sources."""
import argparse
import csv
import hashlib
import os
import re
import subprocess
import tempfile
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

HERE = Path(__file__).resolve().parent
REVISION = "9097e2f90e66d2f6244209cb1c07f7120d17ec53"
MODULE = "OMAReductions.R_Green46_green_46_variants_lower_R3_H2_R1"
EXPECTED = {"propext", "Classical.choice", "Quot.sound"}


def original(row, repository):
    oid = row["git_blob"]
    data = None
    if repository:
        result = subprocess.run(["git", "cat-file", "blob", oid], cwd=repository,
                                stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
        if result.returncode == 0:
            data = result.stdout
    if data is None:
        url = row["source"].replace("github.com", "raw.githubusercontent.com").replace("/blob/", "/")
        data = subprocess.check_output(["curl", "-fsSL", "--retry", "3", "--max-time", "60", url])
    digest = hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()
    if digest != oid:
        raise ValueError(f"Source mismatch for {row['official_file']}")
    return data.decode()


def make_module(src, module):
    src = re.sub(r"^import ", "public import ", src, flags=re.M)
    if module.startswith("Leaf"):
        src, hits = re.subn(r"^theorem OMA\.solution\b", "public theorem GreenR1Result." + module,
                            src, flags=re.M)
        assert hits == 1, module
    else:
        imports = list(re.finditer(r"^public import .+$", src, flags=re.M))
        i = imports[-1].end()
        src = src[:i] + "\n\n@[expose] public section\n" + src[i:]
    return "module\n" + src


def run(project, repository, jobs, temp):
    rev = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=project, text=True).strip()
    if rev != REVISION:
        raise ValueError(f"Expected formal-conjectures at {REVISION}, found {rev}")
    subprocess.run(["lake", "build", "FormalConjectures.GreensOpenProblems.«46»"], cwd=project, check=True)
    path = subprocess.check_output(["lake", "env", "printenv", "LEAN_PATH"], cwd=project, text=True).strip()
    lean = subprocess.check_output(["lake", "env", "which", "lean"], cwd=project, text=True).strip()
    path_entries = [str((project / p).resolve()) for p in path.split(os.pathsep) if p]
    env = dict(os.environ, LEAN_PATH=os.pathsep.join([str(temp), *path_entries]))
    rows = list(csv.DictReader((HERE / "sources.tsv").read_text().splitlines(), delimiter="\t"))
    sources = {row["module"]: make_module(original(row, repository), row["module"]) for row in rows}
    sources[MODULE] = make_module((HERE / "Reduction.lean").read_text(), MODULE)
    sources["Complete"] = (HERE / "Complete.lean").read_text()
    pending = {}
    for name, src in sources.items():
        file = temp.joinpath(*name.split(".")).with_suffix(".lean")
        file.parent.mkdir(parents=True, exist_ok=True)
        file.write_text(src)
        pending[name] = set(re.findall(r"^(?:public )?import (\S+)", src, flags=re.M)) & sources.keys()

    def compile_module(name):
        print(f"Checking {name}", flush=True)
        path = Path(*name.split("."))
        result = subprocess.run([lean, "-j2", "-o", str(path.with_suffix(".olean")), str(path.with_suffix(".lean"))],
                                cwd=temp, env=env, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
        if result.returncode:
            raise RuntimeError(f"{name} failed\n{result.stdout}")
        if name == "Complete":
            m = re.search(r"'OMA\.solution' depends on axioms:\s*\[([^]]*)\]", result.stdout)
            if not m or set(map(str.strip, m[1].split(","))) != EXPECTED:
                raise RuntimeError(f"Unexpected axiom report\n{result.stdout}")
            print(m[0], flush=True)

    built = set()
    with ThreadPoolExecutor(max_workers=jobs) as pool:
        while pending:
            ready = sorted(k for k, deps in pending.items() if deps <= built)
            if not ready:
                raise RuntimeError(f"Missing dependency among {list(pending)}")
            fs = {pool.submit(compile_module, k): k for k in ready}
            for f in as_completed(fs):
                f.result()
                built.add(fs[f])
                del pending[fs[f]]


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("formal_conjectures", type=Path)
    parser.add_argument("--oma", type=Path, help="Use objects from this local open-math-agents clone when available.")
    parser.add_argument("--jobs", type=int, default=2)
    args = parser.parse_args()
    if args.jobs < 1:
        parser.error("--jobs must be positive")
    with tempfile.TemporaryDirectory(prefix="green46-r3h2-") as folder:
        run(args.formal_conjectures.resolve(), args.oma, args.jobs, Path(folder))
