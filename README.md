# Meta-heurísticas — Engenharia Elétrica / UFMT

Site da disciplina: https://fproencadealbuquerque.github.io/metaheuristicas/

## Como adicionar uma aula nova

1. Coloque o PDF em `arquivos/aulas/` (e a lista em `arquivos/listas/`).
2. Copie o bloco `::: {.aula #aula-01}` em `aulas.qmd` (e em `listas.qmd`), troque o id, o título, os tópicos, o PDF e a figura.
   Figuras ficam em `imagens/`; as atuais são geradas por `python scripts/ilustracoes.py imagens` (matplotlib).
3. Faça commit e push para `main`. O site é republicado sozinho em ~1 minuto (aba **Actions**).
