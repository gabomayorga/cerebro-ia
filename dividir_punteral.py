import json
from pathlib import Path
from datetime import datetime

inbox = Path(r"C:\Users\gabom\cerebro-ia\00_inbox_migracion")
out_dir = inbox / "extracciones" / "punteral_subtemas"
out_dir.mkdir(parents=True, exist_ok=True)

SUBTEMAS = {
    "00_contexto_maestro": ["propuesta de valor", "punteral os", "plan 26", "manuales punteral", "liderazgo", "leadership", "diagnostico inicial", "silverio", "cruz", "pagina corporativa", "sitio web punteral"],
    "01_ventas_netas_y_profit": ["ventas netas", "base canonica", "base canónica", "tasa matriz", "mahepca", "intercompania", "intercompañia", "anulaciones", "devoluciones", "retenciones", "profit", "abi"],
    "02_cobranza_y_credito": ["cobranza", "por cobrar", "credito", "crédito", "tramo", "cartera", "whatsapp", "cotizador de cobros", "regimen administrado", "régimen administrado"],
    "03_punteral_200_mesa": ["punteral 200", "mesa de desarrollo", "hito usd 150k", "chat 1 —", "chat 2 —", "chat 3 —", "chat 4 —", "chat 5 —", "chat 6"],
    "04_productos_y_logistica": ["permatex", "lagz", "cnp", "franklin", "camisas", "demanda", "baja y alta rotacion", "desengrasante", "consumibles", "cabriales"],
    "05_equipo_y_comisiones": ["comisiones", "compensacion", "compensación", "ruta inteligente", "visita inteligente", "mapa de clientes", "geolocalizados", "fuerza ventas", "oficina", "dpsa"]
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
        # Si un chat es muy largo, conserva inicio (reglas) + final (conclusiones)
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
