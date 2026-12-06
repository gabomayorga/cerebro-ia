# Punteral — Cobranza, Crédito y Caja

## 1. Separación Obligatoria de los 3 Reportes (No mezclar)
1. **Reporte Diario de Cobranza Real por Zona (Reporte 1):**
   - **Autoridad:** Manual Operativo **v2.4** + Prompt Maestro **v1.3**.
   - **Qué mide:** Dinero efectivamente recibido por zona (sin aging ni cartera).
   - **Fuentes:** `CP COBROS` + `BS COBROS` (7 oficinas) + Maestro de Cobranzas 4.0 + `FCXC` (para desglose fiscal/no fiscal).
   - **Fecha oficial:** `FEC INC` (fecha de procesamiento).
   - **Regla crítica de conversión:** Tanto `CP` (divisa) como `BS` vienen expresados en bolívares en Profit; **ambos se dividen entre la Tasa Matriz correspondiente a su `FEC INC`**.
   - **Validación separada:** El total de cobranza real (CP + BS) y la clasificación fiscal (`FCXC`) se validan de forma independiente.
   - **Exclusiones y ajustes:** Retenciones quedan fuera. `AJPA/AJPM/AJNA/AJNM` no suman cobranza adicional y heredan la clasificación (fiscal/no fiscal) del documento al que se aplican (determinado por correlativos). Si un cobro se anula y se reingresa (caso JOB), se conserva en su fecha original y se neutraliza el reingreso.
   - **Estructura:** Hojas `Resumen`, `Diario` y `Recibos`.

2. **Reporte de Cobranza por Tramo / Aging (Reporte 2):**
   - **Qué mide:** Antigüedad que tenía la deuda efectivamente cobrada.
   - **Tramos:** Contado, 1–7, 8–14, 15–29, 30–59, 60+, más Anticipo real y `POR ASIGNAR` (solo como residual final; prohibido imputar sin evidencia).

3. **Reporte Global de Cuentas por Cobrar (CxC):**
   - **Autoridad:** Manual Operativo **v5.0** + Plantilla Canónica v1.0.
   - **Qué mide:** Cartera pendiente al momento de la descarga.
   - **Fuentes:** 7 archivos CxC de Profit descargados **antes de las 10:00 a. m.** + Maestro de Cobranzas + Tasas BCV.
   - **Moneda:** Exclusivamente en **$ BCV** (revaluación solo con autorización expresa).
   - **Tramos oficiales v5.0:** `0–15`, `16–30`, `31–45` y `46+` días.
   - **Conteo exclusivo:** Cada cliente se cuenta una sola vez, clasificado según su documento pendiente de mayor antigüedad.
   - **Entregables:** Reporte Global + 9 operativos por oficina (Falcón incluye De Luttis; DPSA incluye MOPAD; Oriente incluye Margarita y Rectiserca).

## 2. Política de Crédito y Control de Mora
- **Condición estándar aprobada:** **14 días de crédito + 7 días de gracia**. Desde el día 22 el cliente pasa a contado.
- **Recuperación de crédito:** Para recuperar el crédito perdido, el cliente debe realizar **3 compras consecutivas de contado**.
- **Control F10 (Seguimiento Preventivo):** Activo para clientes con documentos de **31 a 45 días**.
- **Régimen Administrado:** Activo para clientes con documentos de **46+ días**.
  - **Regla operativa:** Tope máximo de despacho = **50% de lo pagado**.
  - **Cálculo de exceso:** Las anulaciones del mes se restan de las ventas del mes para medir el cumplimiento real.
- **Cuentas con seguimiento separado:** De Luttis, MOPAD y Rectiserca (se muestran aparte en reportes y metas, sin duplicar en el total global).

## 3. Protocolo de Intervención (+60 días)
Enfoque de máximo impacto en 3 pasos, sin doble cobranza:
1. **Alinear con el jefe de oficina:** Verificar saldo exacto, gestiones previas y definir **un único responsable** de la conversación.
2. **Contactar (WhatsApp → Llamada):** Buscar siempre una salida concreta:
   - *Reconoce deuda* → fecha/monto de pago o acuerdo semanal.
   - *Discute saldo o ya pagó* → identificar documento/comprobante y asignar revisión.
   - *No responde o incumple* → escalar al responsable autorizado.
3. **Seguimiento único:** Registrar en cuadro simple (`Cliente/Oficina`, `Saldo +60`, `Situación`, `Responsable`, `Próxima acción y fecha`) hasta cerrar.

## 4. Herramientas y Automatizaciones Operativas
- **Simplificación y Conciliación de Cobros (Google Sheets + Apps Script V5.33):**
  - Responsable operativa única: **María José** (un solo Gmail).
  - Flujo: Captura correos de las 7 oficinas con plantillas estrictas (`DEPÓSITO` / `VENTA ESPECIAL`) → cruza con extractos bancarios → bandeja Kanban (*Por conciliar* / *Para Profit* / *Cerrados con comprobante pendiente*).
  - **Regla de comprobante pendiente:** Es alerta, **no bloquea** el cierre en Profit; dispara solicitud automática al vendedor y, al registrar el código de Profit, envía aviso automático de cierre a la oficina.
- **Cotizador de Cobros (Cloudflare v4.3.1):** Distribuye un pago en Bs. entre múltiples facturas/NP en orden, consulta tasa BCV automática, calcula recálculo proporcional y muestra cuánto falta para cancelar el último documento.
- **Estados de Cuenta y Cobranza WhatsApp (tipo Cashea):**
  - *V0 actual (asistido):* PDF A4 individual por cliente (Manual V2, cruce por RIF) + mensaje WhatsApp informativo (y variante 31+ días) desde el número **PUNTERAL COBRANZAS**.
  - *V1 futura:* WhatsApp Cloud API + Supabase + Next.js.
