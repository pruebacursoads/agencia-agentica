"""Lee TikTok público: perfiles, videos destacados y enlaces de un nicho. Sin claves y sin costo.

  python herramientas/tiktok.py perfil @cuenta [--cantidad 30]
  python herramientas/tiktok.py virales @cuenta1 @cuenta2 [--top 3] [--dias 120]
  python herramientas/tiktok.py enlaces enlaces.txt [--top 3]
  python herramientas/tiktok.py video <enlace> [<enlace>]        (voz y cuadros; acepta enlaces cortos)
  python herramientas/tiktok.py pruebas <enlace> --carpeta entregables/AAAA-MM-DD   (capturas y enlaces para mostrar)
  python herramientas/tiktok.py detalle <enlace> [<enlace>]      (revisa todos los cuadros)

Deja todo en datos/tiktok/. Solo lee contenido público, pocas cuentas y con pausas.
"""
import argparse, json, re, statistics, sys, time
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timedelta, timezone
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
SALIDA = RAIZ / "datos" / "tiktok"
LIMA = timezone(timedelta(hours=-5))
for s in (sys.stdout, sys.stderr):
    s.reconfigure(encoding="utf-8", errors="replace")


def ydl(**extra):
    import yt_dlp

    class Callado:
        def debug(self, m): pass
        def info(self, m): pass
        def warning(self, m): pass
        def error(self, m): pass
    return yt_dlp.YoutubeDL({"quiet": True, "no_warnings": True, "noprogress": True, "logger": Callado(),
                             "socket_timeout": 20, "retries": 2, **extra})


def limpiar(e, cuenta=None):
    n = lambda k: int(e.get(k) or 0)
    vistas = n("view_count")
    inter = n("like_count") + n("comment_count") + n("repost_count") + n("save_count")
    ts = e.get("timestamp")
    vid = str(e.get("id"))
    autor = cuenta or e.get("uploader") or "usuario"
    return {"id": vid, "cuenta": autor, "url": f"https://www.tiktok.com/@{autor}/video/{vid}",
            "fecha": datetime.fromtimestamp(ts, LIMA).strftime("%Y-%m-%d") if ts else None, "duracion_s": e.get("duration"),
            "vistas": vistas, "likes": n("like_count"), "comentarios": n("comment_count"),
            "compartidos": n("repost_count"), "guardados": n("save_count"),
            "interaccion_pct": round(100 * inter / vistas, 2) if vistas else None,
            "texto": (e.get("description") or e.get("title") or "").strip()}


def leer_perfil(cuenta, cantidad=30):
    cuenta = re.sub(r"^.*tiktok\.com/", "", cuenta.strip()).split("?")[0].strip("/@ ")
    if not re.fullmatch(r"[\w.\-]{2,40}", cuenta):
        raise ValueError(f"«{cuenta}» no parece una cuenta de TikTok")
    error = None
    for intento in range(2):
        try:
            with ydl(extract_flat=True, playlistend=cantidad) as y:
                info = y.extract_info(f"https://www.tiktok.com/@{cuenta}", download=False)
            videos = [limpiar(e, cuenta) for e in info.get("entries") or [] if e]
            break
        except Exception as ex:
            error = ex
            time.sleep(2)
    else:
        raise RuntimeError(f"@{cuenta}: TikTok no dejó leer el perfil (privado, con restricción o bloqueo temporal)") from error
    con_vistas = [v["vistas"] for v in videos if v["vistas"]]
    normal = statistics.median(con_vistas) if con_vistas else 0
    for v in videos:
        v["veces_lo_normal"] = round(v["vistas"] / normal, 1) if normal else None
    datos = {"cuenta": cuenta, "leido": datetime.now(LIMA).isoformat(timespec="minutes"),
             "vistas_normales": int(normal), "videos": videos}
    SALIDA.mkdir(parents=True, exist_ok=True)
    (SALIDA / f"perfil_{cuenta}.json").write_text(json.dumps(datos, ensure_ascii=False, indent=1), encoding="utf-8")
    return datos


def leer_enlace(url):
    with ydl() as y:
        return limpiar(y.extract_info(url, download=False))


def muestra(videos, n=10):
    print("| Fecha | Cuenta | Vistas | Veces lo normal | Interacción | Guardados | Seg | Texto |\n|---|---|---|---|---|---|---|---|")
    for v in videos[:n]:
        t = re.sub(r"[\s|]+", " ", v["texto"])[:70]
        print(f"| {v['fecha']} | @{v['cuenta']} | {v['vistas']:,} | {v.get('veces_lo_normal') or '-'} | {v['interaccion_pct']} % "
              f"| {v['guardados']:,} | {v['duracion_s']} | [{t}]({v['url']}) |")


_modelo = None


def transcribir(video, nombre):
    """Audio a texto en la propia computadora. PyAV decodifica: no hace falta instalar ffmpeg."""
    global _modelo
    import av, numpy as np
    from faster_whisper import WhisperModel
    partes = []
    with av.open(str(video)) as c:
        if not c.streams.audio:
            return ""
        r = av.AudioResampler(format="s16", layout="mono", rate=16000)
        for cuadro in c.decode(audio=0):
            partes += [x.to_ndarray().reshape(-1) for x in r.resample(cuadro)]
        partes += [x.to_ndarray().reshape(-1) for x in r.resample(None)]
    if not partes:
        return ""
    audio = np.concatenate(partes).astype(np.float32) / 32768
    if _modelo is None:
        _modelo = WhisperModel(nombre, device="cpu", compute_type="int8")
    segs, _ = _modelo.transcribe(audio, beam_size=1, vad_filter=True)
    return "\n".join(f"[{int(s.start)//60:02d}:{int(s.start)%60:02d}] {s.text.strip()}" for s in segs)


def hoja_de_cuadros(video, destino, cada=3, maximo=15):
    """Una sola imagen con un cuadro cada 3 segundos; la primera fila muestra el gancho."""
    import av
    from PIL import Image
    tomas, siguiente = [], 0.0
    with av.open(str(video)) as c:
        for f in c.decode(video=0):
            if f.time is not None and f.time >= siguiente:
                im = f.to_image()
                im.thumbnail((300, 534))
                tomas.append(im)
                siguiente += 1 if siguiente < 3 else cada
                if len(tomas) >= maximo:
                    break
    if not tomas:
        return False
    an, al = tomas[0].size
    col = 5
    hoja = Image.new("RGB", (an * col, al * -(-len(tomas) // col)), "#0b1437")
    for i, im in enumerate(tomas):
        hoja.paste(im, (an * (i % col), al * (i // col)))
    hoja.save(destino, quality=82)
    return True


def detallar(video, carpeta):
    """Revisa TODOS los cuadros para hallar cortes y guarda hojas con 2 cuadros por segundo del video completo."""
    import av, numpy as np
    from PIL import Image, ImageDraw
    previo, cambios, tomas, siguiente, total, t = None, [], [], 0.0, 0, 0.0
    with av.open(str(video)) as c:
        for f in c.decode(video=0):
            if f.time is None:
                continue
            t, total = f.time, total + 1
            g = f.reformat(width=72, height=128, format="rgb24").to_ndarray().astype(np.int16)
            if previo is not None:
                d = np.abs(g - previo).mean(axis=(1, 2))
                cambios.append((t, float(d[:64].mean()), float(d[64:].mean())))
            previo = g
            if t >= siguiente:
                im = f.to_image(); im.thumbnail((216, 384))
                ImageDraw.Draw(im).rectangle((0, 0, 58, 16), fill="black"); ImageDraw.Draw(im).text((4, 2), f"{t:05.1f} s", fill="white")
                tomas.append(im); siguiente += 0.5
    cortes = {"completo": [], "arriba": [], "abajo": []}
    for i, (tt, a, b) in enumerate(cambios):
        cerca = cambios[max(0, i - 6):i] + cambios[i + 1:i + 7]
        base_a = statistics.median(x[1] for x in cerca) if cerca else 0
        base_b = statistics.median(x[2] for x in cerca) if cerca else 0
        sa, sb = a > 18 and a > 3 * base_a + 4, b > 18 and b > 3 * base_b + 4
        zona = "completo" if sa and sb else "arriba" if sa else "abajo" if sb else None
        if zona and (not cortes[zona] or tt - cortes[zona][-1] > 0.25):
            cortes[zona].append(round(tt, 2))
    for viejo in carpeta.glob("detalle-*.jpg"):
        viejo.unlink()
    hojas = []
    for n in range(0, len(tomas), 24):
        parte = tomas[n:n + 24]; an, al = parte[0].size
        h = Image.new("RGB", (an * 8, al * -(-len(parte) // 8)), "#0b1437")
        for i, im in enumerate(parte):
            h.paste(im, (an * (i % 8), al * (i // 8)))
        nombre = f"detalle-{n // 24 + 1}.jpg"; h.save(carpeta / nombre, quality=80); hojas.append(nombre)
    datos = {"duracion_s": round(t, 1), "cuadros_revisados": total, "cuadros_mirables": len(tomas), "cortes": cortes, "hojas": hojas}
    (carpeta / "detalle.json").write_text(json.dumps(datos, ensure_ascii=False, indent=1), encoding="utf-8")
    return datos


def pruebas(enlaces, destino):
    """Deja videos-revisados.md con capturas, enlace y cifras de cada video analizado, para que cualquiera lo compruebe."""
    from PIL import Image, ImageDraw, ImageFont
    destino = (RAIZ / destino).resolve()
    if not destino.is_relative_to((RAIZ / "entregables").resolve()):
        sys.exit("La carpeta debe estar dentro de entregables/")
    (destino / "capturas").mkdir(parents=True, exist_ok=True)
    partes = ["# Videos revisados", "Videos públicos de TikTok. Toca el enlace para ver cada original."]
    for u in enlaces:
        m = re.search(r"(\d{15,})", u)
        f = SALIDA / m.group(1) / "ficha.json" if m else None
        if not f or not f.exists():
            print("AVISO: primero analiza con «video»:", u); continue
        v, p = json.loads(f.read_text(encoding="utf-8")), SALIDA / f"perfil_{json.loads(f.read_text(encoding='utf-8'))['cuenta']}.json"
        leido = datetime.fromtimestamp(f.stat().st_mtime, LIMA).strftime("%d/%m/%Y %H:%M")
        try:
            normal = (json.loads(p.read_text(encoding="utf-8")) if p.exists() else leer_perfil(v["cuenta"]))["vistas_normales"]
        except Exception:
            normal = 0
        partes.append(f"## @{v['cuenta']}")
        partes.append(f"**{v['vistas']:,} vistas" + (f" · {v['vistas'] / normal:.1f} veces lo normal de su cuenta" if normal else "") + "**")
        partes.append(f"[Ver el video original en TikTok]({v['url']})")
        hoja = SALIDA / v["id"] / "hoja.jpg"
        if hoja.exists():
            im = Image.open(hoja).convert("RGB"); an = im.width // 5; al = round(an * 534 / 300) if im.height % round(an * 534 / 300) == 0 else im.height // max(1, round(im.height / (an * 16 / 9)))
            tiempos = [0, 1, 2, 3] + [3 * k for k in range(2, 13)]
            total = min(15, 4 + max(0, int(v["duracion_s"] // 3) - 1)); letra = ImageFont.load_default(size=max(18, an // 12))
            for fila, titulo in enumerate(("Los primeros segundos", "Cómo continúa")):
                if (fila + 1) * al > im.height or fila * 5 >= total:
                    break
                tira = im.crop((0, fila * al, an * 5, (fila + 1) * al)); d = ImageDraw.Draw(tira)
                for c in range(5):
                    if fila * 5 + c < total:
                        d.rounded_rectangle((an * c + 8, 8, an * c + 8 + an // 4, 8 + an // 8), 8, fill="#050a18"); d.text((an * c + 16, 11), f"{tiempos[fila * 5 + c]} s", fill="#ffd23f", font=letra)
                nombre = f"capturas/{v['id']}-{fila + 1}.jpg"; tira.save(destino / nombre, quality=88)
                partes += [f"### {titulo}", f"![Capturas del video de @{v['cuenta']}]({nombre})"]
        partes.append("| Publicado | Duración | Me gusta | Comentarios | Guardados | Compartidos | Leído |\n|---|---|---|---|---|---|---|\n"
                      f"| {v['fecha']} | {v['duracion_s']} s | {v['likes']:,} | {v['comentarios']:,} | {v['guardados']:,} | {v['compartidos']:,} | {leido} |")
    (destino / "videos-revisados.md").write_text("\n\n".join(partes) + "\n", encoding="utf-8")
    print("Listo:", (destino / "videos-revisados.md").relative_to(RAIZ).as_posix())


def bajar(v):
    carpeta = SALIDA / v["id"]
    carpeta.mkdir(parents=True, exist_ok=True)
    listo = next(carpeta.glob("video.*"), None)
    if not listo:
        with ydl(format="best[height<=720]/best", outtmpl=str(carpeta / "video.%(ext)s")) as y:
            y.extract_info(v["url"], download=True)
        listo = next(carpeta.glob("video.*"), None)
    return v, listo


def analizar(videos, modelo, conservar):
    pendientes = [v for v in videos if not (SALIDA / v["id"] / "ficha.json").exists()]
    with ThreadPoolExecutor(3) as ej:
        trabajos = [(v, ej.submit(bajar, v)) for v in pendientes]
        for v, t in trabajos:
            carpeta = SALIDA / v["id"]
            try:
                _, archivo = t.result()
                if not archivo:
                    raise RuntimeError("no llegó el video")
                v["transcripcion"] = transcribir(archivo, modelo)
                v["hoja"] = "hoja.jpg" if hoja_de_cuadros(archivo, carpeta / "hoja.jpg") else None
                (carpeta / "ficha.json").write_text(json.dumps(v, ensure_ascii=False, indent=1), encoding="utf-8")
                if not conservar:
                    archivo.unlink()
            except Exception as ex:
                print(f"\nAVISO: no pude analizar {v['url']}: {str(ex)[:160]}")
    for v in videos:
        f = SALIDA / v["id"] / "ficha.json"
        if f.exists():
            d = json.loads(f.read_text(encoding="utf-8"))
            print(f"\n### @{v['cuenta']} · {v['vistas']:,} vistas · {v['url']}")
            print(f"Ficha: datos/tiktok/{v['id']}/ficha.json · Cuadros: datos/tiktok/{v['id']}/hoja.jpg")
            print(d.get("transcripcion") or "(sin voz)")


def main():
    p = argparse.ArgumentParser(description="TikTok público, sin claves")
    s = p.add_subparsers(dest="orden", required=True)
    a = s.add_parser("perfil"); a.add_argument("cuenta"); a.add_argument("--cantidad", type=int, default=30)
    for nombre, arg in (("virales", "cuentas"), ("enlaces", "archivo"), ("video", "enlaces")):
        b = s.add_parser(nombre)
        b.add_argument(arg, nargs=None if nombre == "enlaces" else "+")
        b.add_argument("--top", type=int, default=3); b.add_argument("--modelo", default="small", choices=["tiny", "base", "small"])
        b.add_argument("--conservar", action="store_true", help="no borrar el video al terminar")
        if nombre == "virales":
            b.add_argument("--cantidad", type=int, default=30); b.add_argument("--dias", type=int, default=120)
    d = s.add_parser("detalle"); d.add_argument("enlaces", nargs="+")
    e = s.add_parser("pruebas"); e.add_argument("enlaces", nargs="+"); e.add_argument("--carpeta", required=True)
    o = p.parse_args()
    if o.orden == "pruebas":
        return pruebas(o.enlaces, o.carpeta)

    if o.orden == "detalle":
        for u in o.enlaces[:3]:
            v, archivo = bajar(leer_enlace(u))
            if not archivo:
                print("AVISO: no llegó el video", u); continue
            r = detallar(archivo, SALIDA / v["id"]); archivo.unlink()
            print(f"@{v['cuenta']} · {v['id']} · {r['duracion_s']} s · {r['cuadros_revisados']} cuadros revisados · hojas: {', '.join(r['hojas'])}")
            for z, c in r["cortes"].items():
                print(f"  cambios de imagen ({z}): {len(c)} → {c}")
        return

    if o.orden == "perfil":
        d = leer_perfil(o.cuenta, min(o.cantidad, 60))
        print(f"@{d['cuenta']} · {len(d['videos'])} videos · vistas normales (mediana): {d['vistas_normales']:,} · leído {d['leido']}\n\nÚltimos:")
        muestra(d["videos"], 10)
        print("\nMejores del periodo:")
        muestra(sorted(d["videos"], key=lambda v: v["vistas"], reverse=True), 5)
        return

    videos, errores = [], []
    if o.orden == "virales":
        with ThreadPoolExecutor(3) as ej:
            for c, t in [(c, ej.submit(leer_perfil, c, min(o.cantidad, 60))) for c in o.cuentas[:10]]:
                try:
                    videos += t.result()["videos"]
                except Exception as ex:
                    errores.append(str(ex))
        desde = (datetime.now(LIMA) - timedelta(days=o.dias)).strftime("%Y-%m-%d")
        videos = [v for v in videos if (v["fecha"] or "") >= desde]
        videos.sort(key=lambda v: (v["veces_lo_normal"] or 0), reverse=True)
    else:
        if o.orden == "video":
            urls = [u for u in o.enlaces if re.match(r"https://(www|vm|vt|m)\.tiktok\.com/", u)][:3]
            errores += [f"no es un enlace de TikTok: {u}" for u in o.enlaces if u not in urls]
        else:
            texto = Path(o.archivo).read_text(encoding="utf-8")
            urls = list(dict.fromkeys(re.findall(r"https://www\.tiktok\.com/@[\w.\-]+/video/\d+", texto)))[:30]
        with ThreadPoolExecutor(3) as ej:
            for u, t in [(u, ej.submit(leer_enlace, u)) for u in urls]:
                try:
                    videos.append(t.result())
                except Exception:
                    errores.append(f"no pude leer {u}")
        videos.sort(key=lambda v: v["vistas"], reverse=True)
    for e in errores:
        print("AVISO:", e)
    if not videos:
        sys.exit("No hay videos para mostrar. Prueba otras cuentas, más --dias, o actualiza: python -m pip install -U \"yt-dlp[default,curl-cffi]\"")
    muestra(videos, 12)
    analizar(videos[:max(0, min(o.top, 6))], o.modelo, o.conservar)


if __name__ == "__main__":
    main()
