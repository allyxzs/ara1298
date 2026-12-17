<p align="center"><img src="assets/demo.gif" alt="ARA 1298 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 1298 logo" width="120"></p>

# ARA 1298 — Asistente de Pequeñas Tiendas

**Listas de reposición, etiquetas de estante y las tareas del día automatizadas — solo en tu máquina.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1298/actions/workflows/ci.yml/badge.svg)

## Qué hace

ARA 1298 automatiza las tareas repetitivas de una pequeña tienda a partir de una lista simple de inventario (SKU, stock, mínimo, precio, costo, unidades vendidas en 7 días). Señala artículos agotados, bajos, parados y en exceso, calcula días de cobertura, margen y clase ABC, sugiere cantidades de reposición que restauran 14 días de cobertura, arma la cola de impresión de etiquetas de estante (cambios de precio, promociones y reposiciones, cada una con código de etiqueta determinístico) y emite una cola de tareas priorizada para el día.

- Tira de etiquetas índigo claro con marcas de código de barras, filtros (todos / alertas / cola de etiquetas) y detalle al hacer clic
- Gráfico stock frente a mínimo generado por el propio código
- Interfaz trilingüe EN (predeterminado) / PT / ES con preferencia guardada
- CLI + API JSON local, demo determinística sin conexión

## Interfaz

![ARA 1298](assets/print.png)

## Gráfico generado por el propio código

![gráfico](assets/grafico.svg)

## Cómo ejecutar

Sin dependencias externas. (Python 3, solo biblioteca estándar)

```bash
./bin/ara1298 demo
./bin/ara1298 automate exemplo/loja.json
./bin/ara1298 grafico assets/grafico.svg
./bin/ara1298 serve   # http://127.0.0.1:12980
make check
```

La CLI acepta `--lang en|pt|es` y `--version`.

## Demo determinística

```text
ARA 1298 — Asistente de Pequeñas Tiendas (demo, 2026-12-17)
- DET-1L   Laundry detergent 1 L    out       stock    0/8    cover   0.0 d  price   14.90  ABC C  order 28
- CAF-250  Ground coffee 250 g      low       stock    4/12   cover   0.8 d  price   18.90  ABC A  order 66
8 SKUs · 487 unidades · 3 etiquetas por imprimir · reposición 2 líneas / 94 unidades / 980.00
```

## Ejemplo de entrada

Ver [`exemplo/loja.json`](exemplo/loja.json) — datos ficticios y fijos (fecha de referencia 2026-12-17), totalmente sin conexión. Cada artículo: `sku`, `name`, `category`, `stock`, `min_stock`, `price`, `cost`, `sold_7d`, opcionales `promo_pct` y `price_changed`.

## API local

| Método | Ruta | Descripción |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1298","porta":12980}` |
| GET | `/api/demo` | plan de tienda de la demo determinística |
| POST | `/api/automate` | analiza `{"items":[...]}` |

## Pruebas

```bash
make test
make check   # pruebas + diff byte a byte del gráfico + demo + ejemplo
```

## Privacidad

Se ejecuta solo en `127.0.0.1:12980`, sin conexión, sin telemetría, sin CDN y sin nube. Tu inventario nunca sale de tu máquina. La interfaz es trilingüe (EN predeterminado, PT, ES) con la preferencia guardada en `localStorage`.

## Límites honestos

Las sugerencias vienen solo de las cifras de stock y ventas que aportas, con datos de demostración ilustrativos; las cantidades de reposición suponen un plazo de proveedor de 5 días y una meta de cobertura de 14 días. Esto **no** sustituye a tu contador, la asesoría fiscal ni las condiciones de tus proveedores.

## Licencia

MIT © 2026 allyxzs. Ver [LICENSE](LICENSE).
