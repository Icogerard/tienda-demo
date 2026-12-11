"""Valida controles de gobernanza del repositorio (archivos, CODEOWNERS, .gitignore)."""
import fnmatch
import pathlib
import sys

RAIZ = pathlib.Path(__file__).resolve().parent.parent
ARCHIVOS = [
    "SECURITY.md",
    ".github/CODEOWNERS",
    ".github/pull_request_template.md",
    ".github/ISSUE_TEMPLATE/config.yml",
]
RUTAS_CRITICAS = [
    "tienda/web.py",
    "scripts/security_gate.sh",
    "gobernanza/raci.csv",
    "requirements.txt",
    ".github/CODEOWNERS",
    "SECURITY.md",
]
fallas = 0


def reporte(ok, mensaje):
    global fallas
    print(("[OK]    " if ok else "[FALLA] ") + mensaje)
    if not ok:
        fallas += 1


def leer_reglas():
    reglas = []
    for linea in (RAIZ / ".github/CODEOWNERS").read_text(encoding="utf-8").splitlines():
        linea = linea.strip()
        if not linea or linea.startswith("#"):
            continue
        partes = linea.split()
        duenos = partes[1:]
        valido = len(partes) >= 2 and all("@" in d for d in duenos)
        reglas.append((partes[0], duenos, valido))
    return reglas


def coincide(patron, ruta):
    p = patron.lstrip("/")
    if p.endswith("/"):
        return ruta.startswith(p)
    if "*" in p:
        return fnmatch.fnmatch(ruta, p) or fnmatch.fnmatch(ruta.split("/")[-1], p)
    return ruta == p or ruta.startswith(p + "/")


for a in ARCHIVOS:
    reporte((RAIZ / a).exists(), f"{a} existe")

ignore = (RAIZ / ".gitignore").read_text(encoding="utf-8").splitlines()
reporte(".env" in ignore, ".gitignore bloquea .env")

if (RAIZ / ".github/CODEOWNERS").exists():
    reglas = leer_reglas()
    validas = [r for r in reglas if r[2]]
    reporte(bool(reglas) and len(validas) == len(reglas), f"CODEOWNERS (sintaxis): {len(validas)} reglas válidas")
    for ruta in RUTAS_CRITICAS:
        duenos = None
        for patron, d, _ in reglas:
            if coincide(patron, ruta):
                duenos = d
        reporte(bool(duenos), f"{ruta} -> {' '.join(duenos) if duenos else 'SIN DUEÑO'}")

print(f"Resultado: {fallas} fallas")
sys.exit(1 if fallas else 0)
