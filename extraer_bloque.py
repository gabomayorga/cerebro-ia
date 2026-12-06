import json
import sys
from pathlib import Path
from datetime import datetime

BLOQUES = {
    "punteral": ["punteral", "cobranza", "ventas netas", "profit", "mahepca", "permatex", "lagz", "cnp", "rectificadora", "plan 26", "ruta inteligente", "tasa matriz", "dpsa", "cabriales", "guayana", "maracaibo", "ojeda", "franklin", "silverio", "german"],
    "aim": ["aim", "bogo", "braumy", "caramel", "vlados", "canaima", "mundo hampton", "acustica", "mopad", "promo xii", "nova ai", "expedicion 979", "manychat", "wrangler", "lovable"],
    "dolly": ["dolly", "hifu", "criolipolisis", "criolipólisis", "botox", "bótox", "kommo", "metaloterapia", "maderoterapia", "fibrosis", "pbserum", "netmask", "black diva", "shirley", "gunny", "ybera", "dermapen"],
    "frameworks": ["hormozi", "leila", "grove", "goldratt", "ogilvy", "mirella crespi", "money models", "scoreboard", "leadership os", "jordan ross"],
    "tecnico": ["fx30", "tamron", "capcut", "davinci", "ffmpeg", "antigravity", "ollama", "dji", "amaran", "cloudflare", "github", "skill"],
    "personal": ["gabriel os", "gtd", "viaticos", "viáticos", "prestamo", "préstamo", "ahorro", "gastos", "maquiavelo", "mentoria", "mentoría"]
}

if len(sys.argv) < 2 or sys.argv[1].lower() not in BLOQUES:
    print("Uso: uv run python extraer_bloque.py <" + "|".join(BLOQUES.keys()) + ">")
    raise SystemExit(1)

bloque = sys.argv[1].lower()
keywords = BLOQUES[bloque]
inbox = Path(r"C:\Users\gabom\cerebro-ia\00_inbox_migracion")
out_dir = inbox / "extracciones"
out_dir.mkdir(parents=True, exist_ok=True)
salida = out_dir / f"bloque_{bloque}.txt"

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
        if not texto:
            continue
        ct = msg.get("create_time") or 0
        nodos.append((ct, role, texto))
    nodos.sort(key=lambda x: x[0])
    return [(r, t) for _, r, t in nodos]

vistos = set()
seleccionados = []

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
        muestra = (titulo + " " + " ".join(t[:300] for _, t in mensajes[:4])).lower()

        if any(k in muestra for k in keywords):
            ts = conv.get("update_time") or conv.get("create_time") or 0
            fecha = datetime.fromtimestamp(ts).strftime("%Y-%m-%d") if ts else "0000-00-00"
            seleccionados.append((fecha, cuenta, titulo, mensajes))

seleccionados.sort(reverse=True)

lineas = [f"=== BLOQUE: {bloque.upper()} | CHATS ENCONTRADOS: {len(seleccionados)} ===\n"]
for fecha, cuenta, titulo, mensajes in seleccionados:
    lineas.append(f"\n{'='*70}\nCHAT: [{fecha}] ({cuenta}) {titulo}\n{'='*70}")
    for role, texto in mensajes:
        # Recorte de seguridad por mensaje individual muy largo (tablas crudas)
        recorte = texto[:2500] + (" ...[recortado]" if len(texto) > 2500 else "")
        lineas.append(f"\n[{role.upper()}]:\n{recorte}")

salida.write_text("\n".join(lineas), encoding="utf-8")
print(f"Listo. Bloque '{bloque}' extraido: {len(seleccionados)} chats.")
print(f"Archivo: {salida} ({salida.stat().st_size / 1024:.1f} KB)")
