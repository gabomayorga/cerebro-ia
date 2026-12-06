# Punteral — Productos, Demanda (CNP) y Logística

## 1. Marco de Demanda e Inventario (Prompt Maestro v1.2)
- **Unidad de análisis:** `Código de producto × Oficina × Período`.
- **Fórmula de demanda visible:** `Demanda visible = Venta neta válida + CNP válida` (excluyendo siempre movimientos internos `PUNTERAL` y `MAHEPCA`).
- **Separación conceptual obligatoria:**
  - `Demanda esperada ≠ Inventario objetivo ≠ Compra sugerida`
  - `Inventario objetivo = Demanda en período de protección + Stock de seguridad`
  - `Compra sugerida = Inventario objetivo − Posición de inventario`
- **Criterio de lento movimiento (V1):** Código sin ventas registradas desde enero del año en curso.

## 2. Reglas Operativas de CNP (Cotizaciones No Procesadas)
- **Cantidad exacta:** Registrar siempre las unidades exactas solicitadas por el cliente (nunca estimaciones).
- **Oficina de origen:** Si el cliente pide en una oficina sin stock y se despacha desde otra, la CNP **debe registrarse en la oficina que no tenía inventario** para ubicar correctamente la demanda.
- **Independencia histórica:** Una venta posterior del mismo cliente/producto/día **no borra** la CNP histórica; se marca como *"Coincidencia por validar"*.

## 3. Flujo Logístico con Franklin (4 Frentes)
1. **Permatex:** Códigos a sostener por oficina, CNP y caja de muestras (15 SKUs base).
2. **Ebiten:** Dónde iniciar, reponer o ampliar surtido (familia independiente).
3. **Camisas en general (SIME, LAVCO, MHP):** Ranking nacional y por oficina. *Nota técnica:* en Profit, muchas camisas LAVCO aparecen descritas como `CYLINDER LINER`.
4. **Camisas alta vs. baja rotación:** Definir política de surtido (local, regional, centralizado o bajo pedido).
- **Sustitutos SIME / LAVCO:** Usar matriz de equivalencia validada para separar demanda original, sustitución y pérdida real.
- **Estándar de adopción:** Mantener la estructura visual del reporte de Franklin (`COD`, `DESCRIPCIÓN`, `OFICINA`, `MOV`, `STOCK SIME`, `STOCK LAVCO`, `PROM VTAS`, `EST. 1 MES`, `REQ`, `COT CLIENTE`, `PEDIDO SUG`), automatizando cálculos con promedio móvil de 6 meses.

## 4. Estrategia por Líneas Clave
- **LAGZ (Guías y Sellos — Principal palanca hacia $200K):**
  - Mercado nacional estimado de guías: **~77.695 uds/mes** (650 clientes activos visibles).
  - Separar siempre guías y sellos (y Plastigage aparte).
  - **Regla de negociación a consignación:** Concentrarse en referencias comunes con mayor brecha de volumen + añadir máximo 1–3 referencias faltantes de alto volumen. Las guías terminadas que no se pidan **no se eliminan**, se redistribuyen a sus equivalentes semiterminadas.
- **Permatex (Modelo de profundidad comercial):**
  - Benchmark: *Pasta de Esmeril* (4 granos en 1, 4x más rápido, usar solo 1 punto por válvula).
  - *Desengrasante pesado:* Enfoque inicial en mantenimiento de máquinas del taller (separar eficacia, compatibilidad de superficie y seguridad).
  - **Lista de precios:** Columnas `Precio a $BCV` y `Precio en $` (sin mostrar "-10%" en encabezados), con nota al pie: *"Precios sujetos a cambios y a disponibilidad de inventario"*.
  - **Materiales V1:** Hoja de venta (5 páginas legibles: conversación + objeciones/demostraciones) y 21 guiones audiovisuales (versión compacta de 8 páginas).
- **Inteligencia de Relación entre Productos (Cross-sell técnico):**
  - Núcleo comercial: *"Si el cliente compra válvulas, necesita guías/sellos/asientos; si no los compra aquí, detectar por qué."*
