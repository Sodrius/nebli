import subprocess, sys, pathlib
C = sys.argv[1]; ini = int(sys.argv[2]); fim = int(sys.argv[3])
qs = []
for f in ("plan/q1.txt", "plan/q2.txt"):
    qs += [l.rstrip("\n") for l in open(pathlib.Path(C)/f) if l.strip()]
lote = qs[ini:fim]
print(len(lote), "consultas:", lote[0].split("=")[0], "->", lote[-1].split("=")[0])
r = subprocess.run(["/usr/bin/python3","-m","nebli.semantica","buscar",C,*lote,"--k","30"],capture_output=True,text=True)
print(r.stdout[-1500:]); print("ERR:", r.stderr[-800:])
