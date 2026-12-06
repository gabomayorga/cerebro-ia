# Infraestructura, Cloudflare, Git y Flujos Técnicos

## 1. Cloudflare, Git y Codex CLI
- **Plataforma:** Uso recurrente de *Cloudflare Workers*, *D1*, *R2* y *Pages*, junto con *Git* y *GitHub* (ramas de trabajo, *pull requests*, *Issues* y *GitHub CLI `gh`*).
- **Codex CLI y MCP:** Ejecución local en *PowerShell* (`codex --version`, `codex resume --last`, perfiles de aprobación/entorno) con *skills* (`mattpocock/skills`, incluyendo configuración de repositorio y flujo de diagnóstico/implementación/pruebas) y conexión vía *MCP* (como el servidor oficial de *Cloudflare* bajo *Code Mode* con `search()` y `execute()`).

## 2. Procesamiento Local de Crudos y Proxies
- **Catálogo con scripts locales:** Uso de *PowerShell* y *FFmpeg/FFprobe* (y opcionalmente *OpenCV* donde aplique) para inventariar archivos, extraer fotogramas y armar hojas de contacto sin mover los originales.
- **Proxies vs. originales:** Generación de copias livianas (ej. *HandBrake* en `Fast 720p30` MP4 conservando audio) para revisión rápida o límites de transferencia, manteniendo los archivos originales intactos para la exportación final.
