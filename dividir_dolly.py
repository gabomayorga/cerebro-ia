import json
from pathlib import Path
from datetime import datetime

inbox = Path(r"C:\Users\gabom\cerebro-ia\00_inbox_migracion")
out_dir = inbox / "extracciones" / "dolly_subtemas"
out_dir.mkdir(parents=True, exist_ok=True)

SUBTEMAS = {
    "00_sistema_dolly_y_equipo": ["dolly", "profesionalizacion", "equipo dolly", "doctora", "asistente chat", "compensacion", "liderazgo", "scoreboard", "orchestration", "oficina"],
    "01_ventas_y_crm": ["vendedora por chat", "kommo", "ventas por chat", "conversion", "criolipolisis", "criolipólisis", "agenda abierta", "seguimiento"],
    "02_marca_y_video_system": ["manual de marca", "video system", "category bible", "tipografia", "hooks", "guionista", "vo", "voz en off", "shirley", "gunny"],
    "03_guiones_y_ofertas": ["hifu", "botox", "bótox", "laser", "láser", "metaloterapia", "maderoterapia", "fibrosis", "pbserum", "netmask", "black diva", "sueroterapia", "dermapen", "exosomas", "pdrn", "peptonas"]
}

archivos = sorted(inbox.rglob("conversations*.json"))

def extraer_mensajes(conv: dict) -> list[tuple[str, str]]:
    mapping = conv.get("mapping") or {}
    nodos = []
    for node in mapping.values():
        msg = (node or {}).get("message")
        if not msg:
            continue
        role = (msg.get("author") or {}).get("role")
        if role not in ("user", "assistant"):
            continue
        parts = (msg.get("content") or {}).get("parts") or []
        texto = "\n".join(p.strip() for p in parts if isinstance(p, str) and p.strip())
        if texto:
            nodos.append((msg.get("create_time") or 0, role, texto))
    nodos.sort(key=lambda x: x[0])
    return [(r, t) for _, r, t in nodos]

vistos = set()
buckets = {k: [] for k in SUBTEMAS}

for archivo in archivos:
    cuenta = archivo.parent.name
    data = json.loads(archivo.read_text(encoding="utf-8"))
    for conv in data:
        cid = conv.get("id") or (conv.get("title"), conv.get("create_time"))
        if cid in vistos:
            continue
        vistos.add(cid)

        titulo = (conv.get("title") or "Sin titulo").strip()
        mensajes = extraer_mensajes(conv)
        muestra = (titulo + " " + " ".join(t[:300] for _, t in mensajes[:3])).lower()

        ts = conv.get("update_time") or conv.get("create_time") or 0
        fecha = datetime.fromtimestamp(ts).strftime("%Y-%m-%d") if ts else "0000-00-00"

        for subtema, kws in SUBTEMAS.items():
            if any(k in muestra for k in kws):
                buckets[subtema].append((fecha, cuenta, titulo, mensajes))

MAX_BYTES = 450_000

for subtema, items in buckets.items():
    items.sort(reverse=True)
    lineas = [f"=== SUBTEMA: {subtema} | CHATS TOTALES: {len(items)} ===\n"]
    tam = 0
    incluidos = 0
    for fecha, cuenta, titulo, mensajes in items:
        seleccion = mensajes if len(mensajes) <= 16 else (mensajes[:6] + [("SISTEMA", "...[mensajes intermedios omitidos]...")] + mensajes[-10:])
        bloque = [f"\n{'='*60}\nCHAT: [{fecha}] ({cuenta}) {titulo}\n{'='*60}"]
        for role, texto in seleccion:
            recorte = texto[:1200] + (" ...[recortado]" if len(texto) > 1200 else "")
            bloque.append(f"\n[{role.upper()}]:\n{recorte}")
        texto_bloque = "\n".join(bloque)
        peso = len(texto_bloque.encode("utf-8"))
        if tam + peso > MAX_BYTES:
            if incluidos == 0:
                lineas.append(texto_bloque[:MAX_BYTES])
                incluidos += 1
            break
        lineas.append(texto_bloque)
        tam += peso
        incluidos += 1

    out_file = out_dir / f"{subtema}.txt"
    out_file.write_text("\n".join(lineas), encoding="utf-8")
    print(f" - {subtema}.txt: {incluidos}/{len(items)} chats ({out_file.stat().st_size / 1024:.1f} KB)")
