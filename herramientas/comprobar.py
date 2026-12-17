"""Comprueba que la agencia quedó bien instalada. No cambia nada ni pide claves.

  python herramientas/comprobar.py
"""
import importlib.util, json, re, shutil, sys, urllib.error, urllib.request
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
AGENTES = ["publicista", "analista", "investigador", "estratega", "productor"]
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
faltan = 0


def linea(ok, nombre, arreglo="", opcional=False):
    global faltan
    faltan += not ok and not opcional
    print(f"{'✓' if ok else '○' if opcional else '✗'} {nombre}" + ("" if ok else f" → {arreglo}"))


v = sys.version_info
linea(v >= (3, 10), f"Python {v.major}.{v.minor}", "instala Python 3.10 o más nuevo")
for modulo, para in (("yt_dlp", "leer TikTok"), ("faster_whisper", "pasar voz a texto"), ("av", "abrir videos"), ("PIL", "armar hojas de imágenes")):
    linea(importlib.util.find_spec(modulo) is not None, f"Herramienta para {para}", "python -m pip install -U -r requisitos.txt")
for a in AGENTES:
    linea((RAIZ / ".agents/agents" / f"{a}.md").is_file(), f"Agente {a}", "vuelve a descargar el paquete")
skills = [p for p in (RAIZ / ".agents/skills").glob("*/SKILL.md")]
linea(len(skills) >= 16, f"{len(skills)} skills", "vuelve a descargar el paquete")
ficha = RAIZ / "negocio/ficha.md"
texto = ficha.read_text(encoding="utf-8") if ficha.is_file() else ""
linea(bool(re.search(r"\*\*Negocio:\*\*[ \t]*\S", texto)), "Ficha de tu negocio", "dile a tu asistente: «Completa mi ficha»")
try:
    json.load(urllib.request.urlopen("http://localhost:8787/api/estado", timeout=3))
    sala = True
except (OSError, ValueError, urllib.error.URLError):
    sala = False
linea(sala, "Sala de mando abierta", "python herramientas/sala.py abrir")
modelo = Path.home() / ".cache/huggingface/hub"
linea(any(modelo.glob("models--Systran--faster-whisper-*")), "Modelo de voz descargado", "se descarga solo la primera vez (cerca de 500 MB)", True)
libre = shutil.disk_usage(RAIZ).free / 1e9
linea(libre > 3, f"Espacio libre: {libre:.0f} GB", "libera al menos 3 GB")
print("\n" + ("Todo listo. Escribe en el chat: Empieza la jornada" if not faltan else f"Falta arreglar {faltan}. Pídele a tu asistente que lo haga contigo."))
sys.exit(1 if faltan else 0)
