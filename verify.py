"""Reproduce the three checks in the public manuscript using only the standard library."""
import csv
import re
import subprocess
import sys
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parent

def require(test, message):
    if not test:
        raise RuntimeError(message)

def main():
    require(sys.version_info >= (3,10), "Please use Python 3.10 or newer.")
    paper = (ROOT / "paper.zh.md").read_text(encoding="utf-8")
    code = re.findall(r'\x60{3}python\n(.*?)\x60{3}', paper, re.DOTALL)
    names = ("intervals", "subsets", "marked")
    require(len(code) == len(names), "Expected exactly three Python appendices.")
    for name, snippet in zip(names,code):
        path = ROOT / "checks" / (name + ".py")
        require(path.read_text(encoding="utf-8") == snippet, "Appendix differs from " + path.name)
    with (ROOT / "data" / "counts.csv").open(encoding="utf-8",newline="") as source:
        rows = list(csv.reader(source))
    data = [tuple(map(int,row)) for row in rows[1:]]
    require([r[0] for r in data] == list(range(1,23)), "Missing tree sizes in table.")
    require(sum(row[1] for row in data[:13]) == 2288, "Inconsistent total through n=13.")
    for letter, name, n in zip("ABC",names,(22,13,0)):
        path = ROOT / "checks" / (name + ".py")
        result = subprocess.run([sys.executable,"-I",str(path)],cwd=ROOT,
                                stdout=subprocess.PIPE,text=True,check=True)
        output = result.stdout.strip().splitlines()
        require(output[-1] == "PASS", "No PASS for " + letter)
        actual = [tuple(map(int,l.split())) for l in output[:-1]]
        require(actual == data[:n], "Count mismatch for " + letter)
        print(f"{letter}  {path.name}  PASS",flush=True)
    lines = [line for line in paper.splitlines() if re.match(r'^\| \d\d \|',line)]
    require(len(lines) == 13, "Expected 13 numerical rows in the manuscript.")
    for k,line in enumerate(lines,10):
        n,t,u,mean = [item.strip().replace(",","") for item in line.split("|")[1:-1]]
        require((int(n),int(t),int(u)) == data[k-1], "Integer table mismatch.")
        require(abs(Fraction(mean)-Fraction(int(u),int(t))) < Fraction(1,20000),
                "Rounded mean mismatch.")
    print("Appendices, integer counts and printed table agree.")
    print("These checks do not independently establish the general proof or priority.")

if __name__ == "__main__":
    main()
