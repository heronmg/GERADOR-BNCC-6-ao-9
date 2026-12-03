# Gerador de Provas Multidisciplinar — BNCC (6º ao 9º Ano)

Aplicação web (zero LaTeX para o usuário) para gerar provas bimestrais e avaliações de **todas as disciplinas do Ensino Fundamental II (6º ao 9º ano)** alinhadas à **BNCC**, com:

- **Estilos de prova adaptados a cada matéria:**
  - *Matemática*: 2 colunas, espaço em branco para cálculos, figuras geométricas e tabelas.
  - *Língua Portuguesa, História, Geografia, Ciências, Língua Inglesa, Arte e Educação Física*: 1 coluna (ou 2 colunas opcional), **caixas de textos de referência para interpretação**, **linhas pautadas** para respostas dissertativas e **esquemas/diagramas didáticos** (linhas do tempo, fluxogramas, tabelas, gráficos).
- **Logos embutidos** (`FPS.png` e `HELO.png`) + envio opcional de qualquer logo PNG/JPG.
- **Saída completa em PDF (.zip):** `Prova.pdf`, `Gabarito_Resolucao.pdf`, `Slides_Correcao.pdf` (opcional) e `fonte_latex/`.

## Como rodar no GitHub Codespaces (ou Docker local)

```bash
unzip -o Gerador_Provas_BNCC_Todas_Disciplinas.zip
docker build -t gerador-bncc-multi .
docker run -p 8080:8080 -e GEMINI_API_KEY="$GEMINI_API_KEY" gerador-bncc-multi
```

Abra a porta **8080** na aba **Ports** do Codespaces.
