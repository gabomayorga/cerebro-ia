import json
from pathlib import Path
from datetime import datetime

inbox = Path(r"C:\Users\gabom\cerebro-ia\00_inbox_migracion")
salida = Path(r"C:\Users\gabom\cerebro-ia\inventario_total.txt")

archivos = sorted(inbox.rglob("conversations*.json"))
if not archivos:
    print("No se encontro ningun conversations*.json en 00_inbox_migracion.")
    raise SystemExit(1)

def primer_mensaje_usuario(conv: dict, max_chars: int = 160) -> str:
    mapping = conv.get("mapping") or {}
    for node in mapping.values():
        msg = (node or {}).get("message")
        if not msg:
            continue
        if (msg.get("author") or {}).get("role") != "user":
            continue
        parts = (msg.get("content") or {}).get("parts") or []
        texto = " ".join(p.strip() for p in parts if isinstance(p, str) and p.strip())
        if texto:
            return texto.replace("\n", " ")[:max_chars]
    return ""

registros = []
vistos = set()

for archivo in archivos:
    cuenta = archivo.parent.name
    try:
        data = json.loads(archivo.read_text(encoding="utf-8"))
    except Exception as e:
        print(f"[Omitido] {archivo}: {e}")
        continue

    nuevos = 0
    for conv in data:
        cid = conv.get("id") or (conv.get("title"), conv.get("create_time"))
        if cid in vistos:
            continue
        vistos.add(cid)
        nuevos += 1

        ts = conv.get("update_time") or conv.get("create_time") or 0
        fecha = datetime.fromtimestamp(ts).strftime("%Y-%m-%d") if ts else "0000-00-00"
        titulo = (conv.get("title") or "Sin titulo").strip().replace("\n", " ")
        snippet = primer_mensaje_usuario(conv)
        registros.append((fecha, cuenta, titulo, snippet))

    print(f" - {cuenta}/{archivo.name}: {len(data)} chats ({nuevos} nuevos)")

registros.sort(reverse=True)
lineas = [f"TOTAL_CHATS: {len(registros)} | ARCHIVOS: {len(archivos)}\n"]
for fecha, cuenta, titulo, snippet in registros:
    lineas.append(f"[{fecha}] ({cuenta}) {titulo} || {snippet}")

salida.write_text("\n".join(lineas), encoding="utf-8")
print(f"\nListo. Total chats unicos: {len(registros)} | Tamano: {salida.stat().st_size / 1024:.1f} KB")
