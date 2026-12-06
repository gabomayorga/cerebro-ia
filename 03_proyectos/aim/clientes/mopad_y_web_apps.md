# Proyectos Web/Apps: MOPAD OS y Notas Técnicas

## 1. MOPAD OS (`sistema.mopad.online`)
- **Contexto:** Sistema operativo para recepción y gestión de órdenes de servicio en MOPAD (rectificadora en Barquisimeto; referente operativo José Miguel).
- **Stack:** Cloudflare Workers, Cloudflare D1 (`mopad-os-db`), Cloudflare R2 y GitHub.
- **Requisitos clave (V2/V3):**
  - Recepción guiada con catálogo de motores precargado, condición general (`Limpio`, `Sucio`, `Contaminado`) y campo de accesorios/faltantes en texto libre (ej. *"Falta 1 cuña"*).
  - Contrato de servicio visible antes de aceptar/firmar (con cédula de quien firma y firma).
  - Validaciones obligatorias explícitas indicando qué campo falta, borrador automático con continuidad si se cierra la pantalla y vista de desglose al hacer clic en el número de orden.

## 2. Notas Técnicas Registradas en el Bloque
- **Punteral Datos (`datos.grupopunteral.com`):** RBAC con roles (`admin`, `operator`, `backup`, `auditor`) integrado con Cloudflare Access (`cf-access-authenticated-user-email`) y bases D1/R2 separadas entre `staging` y producción.
- **Promo XII Summit:** Aplicación en Cloudflare Workers + D1 (`promo-xii-summit`) con registro por cédula autorizada, códigos QR y control de acceso.
