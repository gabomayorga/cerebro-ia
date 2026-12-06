from pathlib import Path

src = Path(r"C:\Users\gabom\cerebro-ia\00_inbox_migracion\extracciones\bloque_tecnico.txt")
out_dir = Path(r"C:\Users\gabom\cerebro-ia\00_inbox_migracion\extracciones\tecnico_subtemas")
out_dir.mkdir(parents=True, exist_ok=True)

texto = src.read_text(encoding="utf-8")
partes = texto.split("=" * 70 + "\nCHAT:")

if len(partes) <= 1:
    partes = texto.split("=" * 60 + "\nCHAT:")

cabecera = partes[0]
chats = [("=" * 70 + "\nCHAT:" + p) if idx > 0 else p for idx, p in enumerate(partes)]

def clasificar(bloque: str) -> str:
    b = bloque.lower()
    if any(k in b for k in ["cloudflare", "worker", "d1", "r2", "wrangler", "dns", "nameserver", "pages.dev", "pages", "rbac", "access", "tunnel", "github", "vercel", "supabase"]):
        return "00_infra_cloudflare_y_git"
    if any(k in b for k in ["codex", "skill", "mcp", "antigravity", "powershell", "python", "apps script", "ffmpeg", "handbrake", "capcut", "api", "prompt", "cursor", "lovable"]):
        return "01_ia_scripts_y_editores"
    return "02_hardware_y_sistemas_web"

MAX_BYTES = 450_000
grupos = {
    "00_infra_cloudflare_y_git": [],
    "01_ia_scripts_y_editores": [],
    "02_hardware_y_sistemas_web": [],
}

for ch in chats[1:]:
    grupos[clasificar(ch)].append(ch)

for nombre, lista in grupos.items():
    lineas = [f"=== SUBTEMA TECNICO: {nombre} | CHATS TOTALES: {len(lista)} ===\n"]
    tam = 0
    incluidos = 0
    for ch in lista:
        peso = len(ch.encode("utf-8"))
        if tam + peso > MAX_BYTES:
            if incluidos == 0:
                lineas.append(ch[:MAX_BYTES])
                incluidos += 1
            break
        lineas.append(ch)
        tam += peso
        incluidos += 1
    destino = out_dir / f"{nombre}.txt"
    destino.write_text("\n".join(lineas), encoding="utf-8")
    print(f" - {nombre}.txt: {incluidos}/{len(lista)} chats ({destino.stat().st_size / 1024:.1f} KB)")
