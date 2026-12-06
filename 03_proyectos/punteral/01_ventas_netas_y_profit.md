# Punteral — Ventas Netas y Profit

## 1. Autoridad Metodológica y Fórmula
- **Documentos rectores:** Manual Operativo de Ventas Netas **v4.0** (v4.1 en revisión), Prompt Maestro v2.2 y Base Canónica vigente.
- **Fórmula oficial:**
  `Venta Neta = Venta Bruta (Multiempresa) − Anulaciones aplicables − Devoluciones aplicables`
- **Estado del reporte:**
  - `FINAL`: Solo cuando existen todas las fuentes (incluyendo exportación de devoluciones de Profit), cuadran los controles y se aprueba el **Gate G10 visual**.
  - `SEMIACTUALIZADO / BORRADOR`: Si falta la exportación de devoluciones de Profit o queda pendiente revisión visual/conciliación.

## 2. Fuentes Oficiales de Profit
1. **Reporte Multiempresa:** Fuente exclusiva de la **Venta Bruta** (incluye Facturación Fiscal + Proyecto X).
2. **Reporte de Anulaciones:** Acumulado desde el inicio del mes hasta la fecha de corte.
3. **Reporte de Devoluciones:** Acumulado del mes (obligatorio para cierre FINAL; la confirmación verbal no sustituye el archivo).
4. **Maestro General de Clientes:** Se construye uniendo dos reportes de Profit:
   - *Clientes con sus Datos Básicos NEW* (código y segmento).
   - *Clientes con sus Datos Generales* (RIF, dirección, ciudad, vendedor, tipo).
   - **Regla de asignación:** Usar exclusivamente `Código Cliente → Segmento`. **Nunca** usar las columnas *Zona* o *Sucursal* para sustituir *Segmento*.
5. **Tasa Matriz Punteral:** Tasa diaria oficial para convertir Bs. a USD (en 2026 equivale a la tasa de la planilla de seguimiento).
   - **IVA:** El campo `NETO` de Profit ya viene sin IVA. **Nunca dividir entre 1,16.**

## 3. Reglas de Exclusión Obligatorias
Excluir siempre de ventas comerciales, anulaciones y análisis de margen a operaciones internas/intercompañía (`GEN`) y a estas razones sociales/RIF:
- **MAHEPCA:** `J296155305`
- **RECTIPUNCA:** `J296659737`
- **Punteral Centro:** `J299847887`
- **Distribuidora Punteral (DPSA):** `J303684548`
- **Punteral Guayana:** `J307286962`
- **Punteral Mara:** `J308388122`
- **Punteral Oriente:** `J401606342`

## 4. Tratamiento de Anulaciones y Devoluciones
- **Fecha efectiva:** Se descuentan en la **fecha en que fueron anuladas o devueltas** (no en la fecha de emisión original de la factura), convertidas a la **Tasa Matriz de ese día**.
- **Emitido y anulado el mismo día (Regla anti doble descuento):**
  - Si la venta aún está incluida en el TC del Multiempresa → descontar **una sola vez**.
  - Si el Multiempresa ya la excluyó (comprobable cuando `Consolidado sin anulados == TC Multiempresa` de esa zona/día) → **no descontar**; dejar registro en `DETALLE A-D` como trazabilidad.
  - Si hay duda → marcar `REVISAR` antes de cerrar.
- **Notas de Pedido vs. Factura Fiscal:**
  - *Facturas Fiscales:* series de 5 y 6 dígitos, más la serie `120xxxx` de Maracaibo.
  - *Proyecto X / Notas de Pedido:* series `6000xxx` (Ojeda), `9200xxxx`, `200xxxxx`, etc.
  - `% Facturación Fiscal = Facturación Fiscal Neta / Venta Neta`.

## 5. Formato Estándar de Entrega
- **Excel anual:** Conserva la estructura de bloques diarios, tabla de 12 columnas por zona (`Zona`, `Venta mes`, `Anulaciones mes`, `Venta neta mes`, `% cumplimiento`, `Facturación mes`, `% facturación`, `Meta acumulada`, `Meta diaria`, `Venta del día`, `Cumplimiento diario`, `TOTAL`) + pestañas `DETALLE A-D`, `TASAS Y PARAMETROS` y `CONTROL EJECUCION`.
- **Resumen ejecutivo obligatorio (6 líneas para copiar y pegar):**
  1. Venta bruta acumulada
  2. Anulaciones y devoluciones aplicadas
  3. Venta neta acumulada
  4. Meta acumulada
  5. Cumplimiento acumulado (%)
  6. Venta neta del día | % de la meta diaria

## 6. Hallazgos Técnicos Conocidos e Integración ABI.lat
- **Brecha Consolidado vs. Multiempresa:** Existe una diferencia histórica en Notas de Pedido (PX) de DPSA (segmentos `01` y `06`). **Regla:** Nunca inventar ajustes manuales para cuadrar; dejar visible como *"Diferencia técnica pendiente"*.
- **ABI.lat (IA conectada a Profit):** Sus generadores de PDF actuales imponen portada y campos internos (*Emitido, Fuente, Elaborado*) que no se pueden quitar vía prompt. Para estados de cuenta limpios a clientes se requiere que el desarrollador habilite una plantilla dedicada A4 vertical o exportar datos en Excel y generar el PDF externamente.
