import ipaddress
import re
import subprocess

DOMINIO_RE = re.compile(
    r"^(?=.{1,253}$)(?!-)[A-Za-z0-9-]{1,63}(?<!-)(\.[A-Za-z0-9-]{1,63})*$"
)


def es_host_valido(host: str) -> bool:
  if not isinstance(host, str) or not host:
    return False
  if host.startswith("-"):
    return False
  try:
    ipaddress.ip_address(host)
    return True
  except ValueError:
    return bool(DOMINIO_RE.match(host))


def ping_sin_validar(host: str):
  return subprocess.run(
      ["ping", "-c", "1", host],
      shell=False,
      capture_output=True,
      text=True,
  )


def ping_con_validacion(host: str):
  if not es_host_valido(host):
    return f"[BLOQUEADO] Host inválido o no permitido: {host!r}"
  res = subprocess.run(
      ["ping", "-c", "1", host],
      shell=False,
      capture_output=True,
      text=True,
  )
  return f"[OK] Código de salida={res.returncode} | {res.stdout.splitlines()[0] if res.stdout else res.stderr.strip()}"


casos = [
    "127.0.0.1",
    "127.0.0.1; id",
    "-V",
    "host invalido con espacios",
]

print("=== SIN VALIDACIÓN (solo lista + shell=False) ===")
for c in casos:
  r = ping_sin_validar(c)
  print(f"Entrada: {c!r} -> rc={r.returncode} | err={r.stderr.strip()}")

print("\n=== CON VALIDACIÓN PREVIA ===")
for c in casos:
  print(f"Entrada: {c!r} -> {ping_con_validacion(c)}")
