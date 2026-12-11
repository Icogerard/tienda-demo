"""Utilidad de diagnóstico (versión corregida)."""
import ipaddress
import subprocess


def resolver(host):
    ipaddress.ip_address(host)  # lanza ValueError si no es una IP válida
    return subprocess.run(["nslookup", host], capture_output=True, text=True, timeout=5).stdout
