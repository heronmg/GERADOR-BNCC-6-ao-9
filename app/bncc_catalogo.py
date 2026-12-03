import json
import os

# -*- coding: utf-8 -*-
"""Perfis de estilo por disciplina e catálogo BNCC (6º ao 9º Ano) para todas as matérias."""

DISCIPLINA_PROFILES = {
    "Matemática": {
        "layout_padrao": "2col",
        "estilo_dissertativa": "espaco_calculo",
        "textos_base_padrao": 0,
        "instrucoes_padrao": "Leia cada questão com atenção. Deixe todos os cálculos registrados na prova. Boa prova!",
        "dica_visual": "figuras geométricas, planos cartesianos, gráficos e tabelas numéricas",
    },
    "Língua Portuguesa": {
        "layout_padrao": "1col",
        "estilo_dissertativa": "linhas",
        "textos_base_padrao": 2,
        "instrucoes_padrao": "Leia atentamente os textos de apoio antes de responder. Utilize letra legível e revise ortografia e pontuação. Boa prova!",
        "dica_visual": "quadros comparativos de gêneros textuais ou esquemas de estrutura textual",
    },
    "Ciências": {
        "layout_padrao": "1col",
        "estilo_dissertativa": "linhas",
        "textos_base_padrao": 1,
        "instrucoes_padrao": "Leia os textos, observe os esquemas e tabelas com atenção e justifique suas respostas dissertativas com base científica. Boa prova!",
        "dica_visual": "esquemas didáticos (cadeia alimentar, ciclos naturais, sistemas do corpo, circuitos), fluxogramas e tabelas de experimentos",
    },
    "História": {
        "layout_padrao": "1col",
        "estilo_dissertativa": "linhas",
        "textos_base_padrao": 2,
        "instrucoes_padrao": "Analise cuidadosamente os documentos e textos históricos apresentados. Fundamente suas respostas dissertativas com argumentos claros. Boa prova!",
        "dica_visual": "linhas do tempo em TikZ, organogramas sociais e quadros comparativos de períodos históricos",
    },
    "Geografia": {
        "layout_padrao": "1col",
        "estilo_dissertativa": "linhas",
        "textos_base_padrao": 1,
        "instrucoes_padrao": "Leia os textos e analise tabelas, gráficos e esquemas com atenção antes de responder. Boa prova!",
        "dica_visual": "tabelas demográficas/climáticas, gráficos de barras em TikZ, rosa dos ventos e esquemas de relevo/camadas",
    },
    "Língua Inglesa": {
        "layout_padrao": "1col",
        "estilo_dissertativa": "linhas",
        "textos_base_padrao": 2,
        "instrucoes_padrao": "Read the reference texts carefully before answering. / Leia os textos de apoio com atenção antes de responder. Good luck!",
        "dica_visual": "quadros de vocabulário, diálogos curtos ou tabelas gramaticais",
    },
    "Arte": {
        "layout_padrao": "1col",
        "estilo_dissertativa": "linhas",
        "textos_base_padrao": 1,
        "instrucoes_padrao": "Leia os textos de contextualização artística com atenção e desenvolva suas análises com clareza e criatividade. Boa prova!",
        "dica_visual": "quadros comparativos de movimentos artísticos, esquemas de cores/composição ou espaço delimitado para esboço",
    },
    "Educação Física": {
        "layout_padrao": "1col",
        "estilo_dissertativa": "linhas",
        "textos_base_padrao": 1,
        "instrucoes_padrao": "Leia atentamente os textos sobre práticas corporais, regras e saúde antes de responder às questões. Boa prova!",
        "dica_visual": "esquemas simples de quadra/posicionamento ou tabelas comparativas de modalidades e capacidades físicas",
    },
}

with open(os.path.join(os.path.dirname(__file__), "bncc_completo.json"), "r", encoding="utf-8") as _f:
    BNCC_CATALOGO = json.load(_f)
