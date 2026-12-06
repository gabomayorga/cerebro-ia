# Punteral — Contexto Maestro

## 1. Identidad y Modelo de Negocio
- **Qué es:** Distribuidora venezolana especializada (+30 años, 7 oficinas, +4.000–5.000 SKUs) de repuestos de motor, herramientas, consumibles y maquinaria para **rectificadoras de motores**.
- **Distinción clave:** Punteral **no es fabricante**, es distribuidora. La fábrica del grupo es **MAHEPCA**.
- **Ventaja competitiva:** No compite por precio, sino por **servicio, disponibilidad y velocidad** (entrega el mismo día en ciudades principales y día siguiente en afueras).

## 2. Propuesta de Valor (Rectificadoras)
- **Promesa central:** *"El aliado #1 de rectificadores de motores en Venezuela."*
- **Lógica de valor:** *"Nosotros administramos el inventario para que nuestros clientes administren su negocio"* / *"El cliente pone el trabajo. Punteral pone la disponibilidad."*
- **3 Motores de compra:** **Confianza**, **Facilidad** y **Rentabilidad** (menos capital inmovilizado, menos búsqueda de proveedores y menor riesgo de detener trabajos).
- **4 Pilares de servicio (cada uno debe tener indicador real):**
  1. Entrega completa.
  2. Portafolio más completo del mercado.
  3. Tiempo de entrega.
  4. Respaldo técnico.
- **Familias prioritarias:** Camisas (SIME, LAVCO, MHP), Bocinas de biela/leva (y línea independiente **EBITEN**), Guías PR/MHP, Reamers/piedras/cuchillas/pilotos, Pasta de esmeril, Camisillas, **LAGZ** (guías, sellos, guías Term) y **Permatex**.

## 3. Estructura Geográfica (7 Oficinas / 10 Zonas)
- **Oficinas operativas:** Caracas, DPSA (Barquisimeto), Centro (Valencia), Maracaibo, Ojeda, Oriente (Anzoátegui) y Guayana.
- **Regla de oro:** Las ventas pertenecen siempre a la **oficina dueña del cliente** (no existen clientes multioficina).
- **Mapa oficial Segmento → Zona:**
  - `01` → Andina
  - `02`, `GC02` → Caracas
  - `03`, `11`, `GC03` → Oriente
  - `04` → Ojeda
  - `05` → Maracaibo
  - `06`, `07` → Occidente (DPSA)
  - `08`, `09` → Centro
  - `10` → Guayana
  - `12` → Falcón
  - `14` → Margarita

## 4. Ruta de Crecimiento: Punteral 200+
- **Baseline:** ~$115K–$130K/mes.
- **Hito 1 ($150K/mes consistentes):**
  - Base operativa: **$115K**
  - Capturar demanda (bajar CNP de 53,1% a ≤30% excl. LAGZ): **+$20K**
  - LAGZ (4.700 → 7.000 uds/mes): **+$5K**
  - Plan 26 + Visita Inteligente: **+$5K**
  - Ebiten (287 → 540 uds/mes): **+$4K**
  - Permatex (165 → 280 uds/mes): **+$1K**
  - **Meta financiera paralela:** Reducir CxC de ~$140K a ~$100K (liberar ~$40K de capital de trabajo).
- **North Star:** **$200K+/mes** (primer semestre 2027).

## 5. Actores Clave y Rol de Gabriel
- **Dirección / Socios:** Silverio (contrata a Gabriel el 2 de junio con misión 200+), José y José Miguel (validación técnica/operativa).
- **Gerencia Comercial:** Cruz (hermano de José; los 7 jefes de oficina le reportan directamente).
- **Rol de Gabriel:** Arquitecto de ejecución comercial y dueño de producto de **Punteral OS**. Opera bajo autoridad formal ambigua; gana legitimidad mediante resultados, data y procesos: *Observar → Comprobar → Estructurar → Proponer → Obtener mandato → Ejecutar → Medir → Escalar*.
- **Límite operativo:** Máximo 3 focos/proyectos de alta intensidad simultáneos. Evitar el patrón *"Gabriel resuelve todo"*; construir capacidades permanentes.

## 6. Arquitectura Tecnológica (Punteral OS)
- **Profit:** Sistema transaccional oficial (no se sustituye a corto plazo).
- **Punteral OS:** Capa de dirección, control y ejecución (Cloudflare Workers, D1, R2).
- **Módulos separados:**
  - `Consulta`: Portal de solo lectura (inventario, precios, tasa BCV).
  - `Reportes / Punteral Datos`: Procesamiento determinístico de reportes gerenciales (Ventas, Cobranza, CxC).

## 7. Reglas Operativas Vigentes
- **Plan 26 (versión 15-oct):** Doble comisión por 30 días calendario en dos vías no acumulables:
  1. *Cliente inactivo:* sin compras en los 6 meses previos.
  2. *Familia no comprada:* sin compras de esa familia comercial en los 6 meses previos (**EBITEN** cuenta como familia independiente).
  - *Condiciones:* gestión comprobable (visita/ruta), pago sujeto a cobro total, excluye anulaciones/devoluciones, validación final de Gerencia.
- **Control obligatorio de oficina (Manual V4):** El jefe de oficina revisa físicamente el **100% de los despachos** antes de salir (código, unidad, cantidad, condición y destinatario), incluso cuando el almacenista prepare con autonomía.
- **Valores en Acción:** Toda iniciativa de cambio cultural sigue la cadena *Valor → Conducta esperada → Acción concreta → Medición → Resultado*.
