import json
from pathlib import Path
from datetime import datetime

inbox = Path(r"C:\Users\gabom\cerebro-ia\00_inbox_migracion")
salida = Path(r"C:\Users\gabom\cerebro-ia\resumen_chats_unificado.md")

archivos = list(inbox.rglob("conversations.json"))
if not archivos:
    print("No se encontro ningun conversations.json en 00_inbox_migracion.")
    raise SystemExit(1)

grupos = {
    "Cobranza Punteral": [],
    "Portal AIM": [],
    "IA / Agentes / Codigo": [],
    "Otros": []
}
vistos = set()
total = 0

for archivo in archivos:
    cuenta = archivo.parent.name
    try:
        data = json.loads(archivo.read_text(encoding="utf-8"))
    except Exception as e:
        print(f"[Omitido por error de formato] {archivo}: {e}")
        continue

    for conv in data:
        conv_id = conv.get("id") or (conv.get("title"), conv.get("create_time"))
        if conv_id in vistos:
            continue
        vistos.add(conv_id)
        total += 1

        titulo = (conv.get("title") or "Sin titulo").strip()
        ts = conv.get("update_time") or conv.get("create_time") or 0
        fecha = datetime.fromtimestamp(ts).strftime("%Y-%m-%d") if ts else "N/A"
        t_low = titulo.lower()

        item = (fecha, f"[{cuenta}] {titulo}")
        if any(k in t_low for k in ["punteral", "cobranza", "cartera", "factura", "cobro"]):
            grupos["Cobranza Punteral"].append(item)
        elif any(k in t_low for k in ["aim", "portal"]):
            grupos["Portal AIM"].append(item)
        elif any(k in t_low for k in ["agente", "ia", "python", "mcp", "rag", "script", "api", "sql", "git"]):
            grupos["IA / Agentes / Codigo"].append(item)
        else:
            grupos["Otros"].append(item)

lineas = [f"# Indice Unificado de Chats ({total} conversaciones en {len(archivos)} cuentas)\n"]
for nombre, items in grupos.items():
    items.sort(reverse=True)
    lineas.append(f"\n## {nombre} ({len(items)})\n")
    for fecha, titulo in items[:50]:
        lineas.append(f"- [{fecha}] {titulo}")

salida.write_text("\n".join(lineas), encoding="utf-8")
print(f"Listo. Archivos procesados: {len(archivos)} | Total chats unicos: {total}")
print(f"Resumen guardado en: {salida}")
for k, v in grupos.items():
    print(f" - {k}: {len(v)} chats")
