#!/usr/bin/env bash
# Instala una herramienta de seguridad con versión fija y verificación SHA-256.
# Uso: scripts/ci/instalar_herramientas.sh gitleaks|trivy
set -euo pipefail
REPO="$(cd "$(dirname "$0")/../.." && pwd)"
HERRAMIENTA="${1:?uso: $0 gitleaks|trivy}"
GITLEAKS_VER=8.21.2
TRIVY_VER=0.58.1
case "$(uname -m)" in
  x86_64) G_ARCH=x64; T_ARCH=64bit ;;
  aarch64|arm64) G_ARCH=arm64; T_ARCH=ARM64 ;;
  *) echo "Arquitectura no soportada: $(uname -m)"; exit 1 ;;
esac
cd "$(mktemp -d)"
case "$HERRAMIENTA" in
  gitleaks)
    BASE="https://github.com/gitleaks/gitleaks/releases/download/v${GITLEAKS_VER}"
    ARCHIVO="gitleaks_${GITLEAKS_VER}_linux_${G_ARCH}.tar.gz"
    SUMAS="gitleaks_${GITLEAKS_VER}_checksums.txt"
    ;;
  trivy)
    BASE="https://github.com/aquasecurity/trivy/releases/download/v${TRIVY_VER}"
    ARCHIVO="trivy_${TRIVY_VER}_Linux-${T_ARCH}.tar.gz"
    SUMAS="trivy_${TRIVY_VER}_checksums.txt"
    ;;
  *) echo "Herramienta desconocida: $HERRAMIENTA"; exit 1 ;;
esac
curl -fsSLO "${BASE}/${ARCHIVO}"
curl -fsSLO "${BASE}/${SUMAS}"
sha256sum --ignore-missing -c "${SUMAS}"
tar -xzf "${ARCHIVO}" "${HERRAMIENTA}"
mkdir -p "${REPO}/bin"
install -m 0755 "${HERRAMIENTA}" "${REPO}/bin/${HERRAMIENTA}"
echo "Instalado: ${REPO}/bin/${HERRAMIENTA}"
