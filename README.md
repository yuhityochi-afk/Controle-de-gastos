# 🐱 Gestor de Despesas — Minha Lista de Desejos

Site pessoal de controle financeiro feito em **um único arquivo HTML** — todos os dados
ficam salvos no `localStorage` do navegador (sem servidor, sem cadastro).

## Como abrir

- Baixe o `index.html` e abra direto no navegador, ou
- sirva a pasta: `python -m http.server 8123` e acesse `http://127.0.0.1:8123/index.html`

## O que tem

| Aba | Recursos |
|---|---|
| **Painel** | barra de saúde do orçamento (renda × gasto × sobra) |
| **Renda** | valor, origem e data |
| **Gastos** | gráficos em 6 formatos (pizza, rosca, colunas, barras, linhas, área), filtros por tipo/categoria/mês, essencial × mimo × desnecessário |
| **Mercados** | mercados visitados com dia da semana |
| **Desejos** | preço fixo, prioridade, data alvo, capa com o gato da sorte |
| **Promoções** | busca automática de encartes (Max Atacadista e Assaí) |
| **Casa & Estoque** | kanban do estoque: Cheio / Aberto / Quase acabando / Acabou |
| **Bilhete Único** | recargas e gastos de transporte |

## Visual

- 6 temas (Padrão, Steampunk, Phoebe Bridgers ×2, Olivia Rodrigo, Cyberpunk Edgerunners, Punisher)
- degradês em todas as superfícies, com paleta própria por tema
- introdução na primeira visita: clique no gato e escolha o tema
- layout responsivo com ajustes para iPhone/Safari

## Ícones

- `icone/logo-gestor.*` — logo do app (PNG de 48 a 512 px + `.ico` multifonte)
- `icone/capa-desejos.jpg` — imagem de capa da lista de desejos
- `icone/Camera118.jpg` — foto original usada no logo

## Projeto Android

`ListaDesejosAndroid/` é um app WebView que carrega o mesmo `index.html`.
