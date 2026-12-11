"""Utilidad de diagnóstico (versión con defecto, para el laboratorio de CI)."""
import subprocess


def resolver(host):
    return subprocess.run(f"nslookup {host}", shell=True, capture_output=True, text=True).stdout
