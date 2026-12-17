<p align="center"><img src="assets/demo.gif" alt="ARA 1298 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 1298 logo" width="120"></p>

# ARA 1298 — Assistente de Pequenas Lojas

**Listas de reposição, etiquetas de prateleira e as tarefas do dia automatizadas — só na sua máquina.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1298/actions/workflows/ci.yml/badge.svg)

## O que faz

O ARA 1298 automatiza as tarefas repetitivas de uma pequena loja a partir de uma lista simples de estoque (SKU, estoque, mínimo, preço, custo, unidades vendidas em 7 dias). Ele sinaliza itens zerados, baixos, parados e em excesso, calcula dias de cobertura, margem e classe ABC, sugere quantidades de reposição que restauram 14 dias de cobertura, monta a fila de impressão de etiquetas de prateleira (mudanças de preço, promoções e reposições, cada uma com código de etiqueta determinístico) e emite uma fila de tarefas priorizada para o dia.

- Tira de etiquetas índigo claro com marcas de código de barras, filtros (todos / alertas / fila de etiquetas) e detalhe ao clicar
- Gráfico estoque × mínimo gerado pelo próprio código
- Interface trilíngue EN (padrão) / PT / ES com preferência salva
- CLI + API JSON local, demo determinística offline

## Interface

![ARA 1298](assets/print.png)

## Gráfico gerado pelo próprio código

![gráfico](assets/grafico.svg)

## Como rodar

Sem dependências externas. (Python 3, só biblioteca padrão)

```bash
./bin/ara1298 demo
./bin/ara1298 automate exemplo/loja.json
./bin/ara1298 grafico assets/grafico.svg
./bin/ara1298 serve   # http://127.0.0.1:12980
make check
```

A CLI aceita `--lang en|pt|es` e `--version`.

## Demo determinística

```text
ARA 1298 — Assistente de Pequenas Lojas (demo, 2026-12-17)
- DET-1L   Laundry detergent 1 L    out       stock    0/8    cover   0.0 d  price   14.90  ABC C  order 28
- CAF-250  Ground coffee 250 g      low       stock    4/12   cover   0.8 d  price   18.90  ABC A  order 66
8 SKUs · 487 unidades · 3 etiquetas a imprimir · reposição 2 linhas / 94 unidades / 980.00
```

## Exemplo de entrada

Veja [`exemplo/loja.json`](exemplo/loja.json) — dados fictícios e fixos (data de referência 2026-12-17), totalmente offline. Cada item: `sku`, `name`, `category`, `stock`, `min_stock`, `price`, `cost`, `sold_7d`, opcionais `promo_pct` e `price_changed`.

## API local

| Método | Rota | Descrição |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1298","porta":12980}` |
| GET | `/api/demo` | plano de loja da demo determinística |
| POST | `/api/automate` | analisa `{"items":[...]}` |

## Testes

```bash
make test
make check   # testes + diff byte a byte do gráfico + demo + exemplo
```

## Privacidade

Roda só em `127.0.0.1:12980`, offline, sem telemetria, sem CDN e sem nuvem. Seu estoque nunca sai da sua máquina. A interface é trilíngue (EN padrão, PT, ES) com a preferência salva em `localStorage`.

## Limites honestos

As sugestões vêm só dos números de estoque e vendas que você fornece, com dados de demonstração ilustrativos; as quantidades de reposição assumem prazo de fornecedor de 5 dias e meta de cobertura de 14 dias. Isso **não** substitui seu contador, orientação fiscal nem as condições dos seus fornecedores.

## Licença

MIT © 2026 allyxzs. Veja [LICENSE](LICENSE).
