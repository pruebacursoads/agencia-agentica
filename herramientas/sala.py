"""Sala de mando: muestra en vivo a los agentes. Solo en esta computadora, sin internet ni claves.

  python herramientas/sala.py abrir
  python herramientas/sala.py jornada "Jornada de hoy"
  python herramientas/sala.py avisar publicista trabajando "Leo 12 anuncios"
  python herramientas/sala.py avisar publicista listo "Hallazgo" --archivo entregables/2026-01-31/01-anuncios.md
  python herramientas/sala.py decision "¿Grabamos hoy la idea 1?" --motivo "Rinde 12 veces lo normal"
  python herramientas/sala.py respuesta
"""
import argparse, json, os, sys, tempfile, time, webbrowser
from datetime import datetime
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlparse

RAIZ = Path(__file__).resolve().parent.parent
ESTADO, ENTREGAS, SALA = RAIZ / "datos" / "sala", RAIZ / "entregables", RAIZ / "sala"
AGENTES = ["director", "publicista", "analista", "investigador", "estratega", "productor"]
TIPOS = {".html": "text/html; charset=utf-8", ".js": "text/javascript; charset=utf-8", ".css": "text/css", ".png": "image/png",
         ".jpg": "image/jpeg", ".webp": "image/webp", ".txt": "text/plain; charset=utf-8"}
for s in (sys.stdout, sys.stderr):
    s.reconfigure(encoding="utf-8", errors="replace")


def guardar(nombre, datos):
    """Escribe de una sola vez para que varios agentes puedan avisar al mismo tiempo."""
    ESTADO.mkdir(parents=True, exist_ok=True)
    fd, tmp = tempfile.mkstemp(dir=ESTADO, suffix=".tmp")
    with os.fdopen(fd, "w", encoding="utf-8") as f:
        json.dump(datos, f, ensure_ascii=False)
    for _ in range(20):
        try:
            os.replace(tmp, ESTADO / f"{nombre}.json")
            return
        except PermissionError:  # Windows: otro proceso lo está leyendo
            time.sleep(0.05)
    os.unlink(tmp)
    sys.exit("No pude guardar el aviso; inténtalo otra vez.")


def leer(nombre, defecto=None):
    for _ in range(5):
        try:
            return json.loads((ESTADO / f"{nombre}.json").read_text(encoding="utf-8"))
        except FileNotFoundError:
            return defecto
        except (PermissionError, ValueError):
            time.sleep(0.03)
    return defecto


def ahora():
    return datetime.now().isoformat(timespec="seconds")


def dentro(ruta, base):
    try:
        r = (RAIZ / ruta).resolve()
        return r if r.is_relative_to(base.resolve()) and r.is_file() else None
    except (OSError, ValueError):
        return None


def todo():
    return {"jornada": leer("jornada"), "decision": leer("decision"), "agentes": {a: leer(a) for a in AGENTES}}


class Sala(BaseHTTPRequestHandler):
    def log_message(self, *a): pass

    def responder(self, codigo, cuerpo, tipo="application/json; charset=utf-8"):
        if not isinstance(cuerpo, bytes):
            cuerpo = json.dumps(cuerpo, ensure_ascii=False).encode()
        self.send_response(codigo)
        for k, v in (("Content-Type", tipo), ("Content-Length", str(len(cuerpo))), ("Cache-Control", "no-store"), ("X-Content-Type-Options", "nosniff")):
            self.send_header(k, v)
        self.end_headers()
        self.wfile.write(cuerpo)

    def local(self):
        p = self.server.server_port
        return self.headers.get("Host") in (f"localhost:{p}", f"127.0.0.1:{p}")

    def do_GET(self):
        if not self.local():
            return self.responder(403, {"error": "solo local"})
        u = urlparse(self.path)
        if u.path == "/api/estado":
            return self.responder(200, todo())
        if u.path == "/api/archivo":
            r = dentro(parse_qs(u.query).get("ruta", [""])[0], ENTREGAS)
            return self.responder(200, {"texto": r.read_text(encoding="utf-8", errors="replace")}) if r and r.suffix == ".md" else self.responder(404, {"error": "no existe"})
        if u.path == "/api/imagen":
            r = dentro(parse_qs(u.query).get("ruta", [""])[0], ENTREGAS)
            return self.responder(200, r.read_bytes(), TIPOS[r.suffix]) if r and r.suffix in (".jpg", ".png", ".webp") else self.responder(404, {"error": "no existe"})
        r = dentro(SALA / (u.path.lstrip("/") or "index.html"), SALA)
        return self.responder(200, r.read_bytes(), TIPOS.get(r.suffix, "application/octet-stream")) if r else self.responder(404, {"error": "no existe"})

    def do_POST(self):
        p = self.server.server_port
        if not self.local() or self.headers.get("Origin") not in (f"http://localhost:{p}", f"http://127.0.0.1:{p}"):
            return self.responder(403, {"error": "solo local"})
        d = leer("decision")
        try:
            r = json.loads(self.rfile.read(min(int(self.headers.get("Content-Length") or 0), 2000)))["respuesta"]
        except (ValueError, KeyError, TypeError):
            r = None
        if self.path != "/api/decision" or not d or r not in ("sí", "no"):
            return self.responder(400, {"error": "pedido no válido"})
        guardar("decision", {**d, "respuesta": r, "respondida": ahora()})
        self.responder(200, {"ok": True})


def abrir(puerto, navegador):
    class Servidor(ThreadingHTTPServer):
        allow_reuse_address = os.name != "nt"
    try:
        srv = Servidor(("127.0.0.1", puerto), Sala)
    except OSError:
        print(f"La sala ya está abierta: http://localhost:{puerto}")
        if navegador:
            webbrowser.open(f"http://localhost:{puerto}")
        return
    print(f"Sala abierta en http://localhost:{puerto}  (Ctrl+C para cerrar)", flush=True)
    if navegador:
        webbrowser.open(f"http://localhost:{puerto}")
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        pass


def main():
    p = argparse.ArgumentParser()
    s = p.add_subparsers(dest="orden", required=True)
    a = s.add_parser("abrir"); a.add_argument("--puerto", type=int, default=8787); a.add_argument("--navegador", action="store_true")
    j = s.add_parser("jornada"); j.add_argument("titulo")
    v = s.add_parser("avisar"); v.add_argument("agente", choices=AGENTES); v.add_argument("estado", choices=["trabajando", "listo", "espera", "problema"])
    v.add_argument("mensaje"); v.add_argument("--archivo")
    d = s.add_parser("decision"); d.add_argument("pregunta"); d.add_argument("--motivo", default="")
    s.add_parser("respuesta")
    o = p.parse_args()
    if o.orden == "abrir":
        return abrir(o.puerto, o.navegador)
    if o.orden == "jornada":
        for n in AGENTES + ["decision"]:
            (ESTADO / f"{n}.json").unlink(missing_ok=True)
        guardar("jornada", {"titulo": o.titulo[:80], "inicio": ahora()})
    elif o.orden == "avisar":
        previo = leer(o.agente) or {"historia": []}
        archivo = previo.get("archivo")
        if o.archivo:
            r = dentro(o.archivo, ENTREGAS)
            if not r:
                sys.exit(f"No encuentro {o.archivo}. Primero guarda el archivo dentro de entregables/ y vuelve a avisar.")
            archivo = r.relative_to(RAIZ).as_posix()
        aviso = {"estado": o.estado, "mensaje": o.mensaje[:180], "hora": ahora()}
        guardar(o.agente, {**aviso, "archivo": archivo, "historia": (previo["historia"] + [aviso])[-12:]})
    elif o.orden == "decision":
        guardar("decision", {"pregunta": o.pregunta[:200], "motivo": o.motivo[:260], "hora": ahora(), "respuesta": None})
    else:
        d = leer("decision")
        return print(f"{d['pregunta']} → {d['respuesta'] or 'sin responder'}" if d else "No hay decisión pendiente")
    print("Aviso enviado a la sala")


if __name__ == "__main__":
    main()
