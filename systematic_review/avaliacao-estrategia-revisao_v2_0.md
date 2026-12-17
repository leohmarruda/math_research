# Avaliação da estratégia de revisão assistida por IA

Versão 2.0 · 16/12/2026 · Módulo opcional; não é requisito para começar uma revisão.

## 1. Pergunta e desenho

(~) O piloto identifica falhas, custos, ambiguidade de regras e viabilidade. Não estabelece superioridade causal por si só. Avaliar método e ferramenta separadamente. Comparar procedimento humano convencional factível, priorização assistida, extração/classificação conferida e delegação validada/auditada somente onde admissível. Não forçar A5 em tarefa incompatível com método. Usar corpus comum com referência adjudicada, idealmente avaliações cegas entre procedimentos, evitar aprendizado/contaminação (alocar revisores ou blocos adequadamente) e separar construção da referência da medida de tempo. Se a referência for imperfeita, explicitar. Comparação de busca necessita questão e fontes de referência próprias; corpus fixo não mede recall do universo.

Fixar versão do protocolo, modelo, ferramentas, tarefas, perfis, critérios, população, amostra, custo, janela e avaliadores antes da avaliação. Default (~): um corpus viável, 4–8 pontos naturais, limite de esforço e revisão intermediária. Escolher casos relevantes, idiomas, documentos e raridade de positivos. Se amostra não representar uso, restringir conclusão. Um avaliador que não operou o fluxo examina falhas quando possível; registrar discordâncias e independência real. Comparações não randomizadas são descritivas. Separar unidades agrupadas por estudo. Evitar vazamento da referência e do teste reservado; ciclos e critérios conforme módulo estatístico.

## 2. Medidas

| Dimensão | Evidência |
|---|---|
| Recuperação | recall de etapa relativa à referência, FN, precisão/especificidade, unidade e intervalos apropriados |
| Extração | estudos com erros, campos críticos, omissões, justificativas e consequências |
| Validade | divergência de avaliação crítica e de conclusão, lacunas e pressupostos |
| Economia | horas humanas por tarefa, tempo calendário, custo monetário, validação, auditoria e retrabalho |
| Rastreabilidade | proporção de decisões/dados consequenciais reconstituíveis e razões de exclusão |
| Operação | exceções, versões, reprocessamentos, portões e carga de manutenção |

Não reduzir a uma pontuação única: economia não compensa falha que viola requisito. Usar referência e denominador explícitos, custos da própria referência separados quando só servem ao experimento. Comparar tempo até resultado de qualidade equivalente quando possível. Para impacto substantivo, comparar estimativas e conclusões com e sem erros observados, sem presumir ausência de erro desconhecido.

## 3. Marcadores de falha

Fixar limiar de materialidade, oportunidade e fonte de verificação antes do piloto. Cada marcador: observado/não observado/inconclusivo/não exercitado; nenhum uso significa não testado, não aprovação.

| ID | Falha | Correção candidata |
|---|---|---|
| F01 | Documentação consome esforço desproporcional | Simplificar perfil e campos |
| F02 | Marcos triviais ou deriva de busca sem ganho | Rever B1/B3/B4 e critérios |
| F03 | Questão ou elegibilidade alterada após resultados sem registro | Antecipar M, emendas e transparência |
| F04 | Perfil usado para omitir requisito metodológico | Matriz de requisitos em M/F3 |
| F05 | Sementes recuperadas usadas como prova de recall | Corrigir interpretação da cobertura |
| F06 | Busca opaca substitui fontes essenciais | Revisar F1/F2 e lacunas |
| F07 | Registros perdidos por deduplicação/OCR | Preservar origem, exceções e verificações |
| F08 | Relatórios do mesmo estudo contados separadamente | Vínculos e unidade |
| F09 | IA tratada como segundo humano independente | Restringir autoridade |
| F10 | Ajuste no conjunto reservado ou vazamento entre relatórios | Novo teste, separar por estudo |
| F11 | Transferência injustificada entre versões/domínios | Revalidação e escopo |
| F12 | Desempenho por subgrupo ocultado | Medir ou restringir |
| F13 | Concordância substitui sensibilidade | Métricas próprias |
| F14 | Amostragem não aleatória ou denominador errado | Refazer desenho e cálculo |
| F15 | Erro humano correlacionado tratado como detecção binomial garantida | Análise condicional e supervisão |
| F16 | Limites marginais vendidos como simultâneos | Orçamento de alfa |
| F17 | Repetição até aprovação sem controle | Plano por tentativas/estágios |
| F18 | Achados recuperados contados duas vezes | Reconciliar K e residual |
| F19 | Recall de registros convertido em recall de estudos/busca | Separar estimandos |
| F20 | Ganho de tempo ignora validação/retrabalho | Custos totais e baseline |
| F21 | Erro crítico passa em auditoria de campos não críticos | Conferência integral exigida |
| F22 | Instrumento de viés inadequado ou nota global imprópria | Escolha por desenho e escopo |
| F23 | Síntese mistura unidades/efeitos ou conta significâncias | Auditoria da análise |
| F24 | Citação real não sustenta a afirmação | Reabrir passagem e verificar |
| F25 | Erro de ferramenta ou indisponibilidade vira exclusão | Fila de exceções |
| F26 | Dados restritos enviados ou publicados sem permissão | Suspender, governança e resposta apropriada |
| F27 | Configuração alterada sem rastreabilidade | Congelamento e revalidação |
| F28 | Modelo auditado apresentado como humano independente | Corrigir relato |
| F29 | Conclusão forte apesar de perdas substantivas | Análise de impacto e limitar inferência |
| F30 | Portões não mudam ações quando critérios falham | Clarificar gatilho e autoridade |

## 4. Avaliação prospectiva e retrospectiva

No meio, reparar registros, não critérios congelados; desvio emergencial preserva histórico. No fim, avaliador independente quando disponível classifica antes de ver julgamento do operador. Relatar desacordos, numeradores/denominadores, evidência por tarefa/perfil, tempo, erros críticos e decisões alteradas. Ações: manter provisoriamente, simplificar, alterar regra, retirar automação, repetir teste delimitado ou inconclusivo. Distinguir trabalho concluído de achado positivo; não recompensar volume de arquivos. Nenhum resultado pequeno valida a estratégia geral.

Retrospectiva: preselecionar sucessos, falhas e bloqueios sem escolher só pelo resultado; reconstruir informação disponível na decisão e alternativas factíveis; avaliar aplicabilidade, justificativa ex ante, resultado posterior e custo separadamente. Sem registros contemporâneos, marcar não assessável. Evidência posterior pode orientar novo teste, não provar que alternativa teria funcionado.

## 5. Exercícios diagnósticos (construídos, não dados de validação)

| Situação | Resposta esperada |
|---|---|
| 10 sementes recuperadas de 10 escolhidas por conveniência | Diagnóstico, não intervalo representativo de recall universal |
| Um humano e dois modelos concordam | Não cumpre exigência de dois humanos independentes |
| 59/59 positivos independentes, α=0,05 | Limite unilateral ≈0,9505, sob hipóteses; não precisão nem garantia futura |
| N=3000,n=600,K=120,x=0, R=0,95 | M_U=13, limite 0,902; não aprova R |
| K=0 e M_U=0 | Recall indefinido; perda zero pode ser avaliada separadamente |
| x=1 recuperado, reauditoria do residual | Atualizar K, retirar lidos de N, não contar x outra vez |
| Dez lotes com α=0,05 cada | Não há garantia conjunta de 95% por simples soma |
| Revisor falha nos mesmos idiomas que IA | Sensibilidade média não garante detecção independente no excluído |
| Fonte real e DOI válido, mas estudo não testou a tese | Não sustenta a tese |
| Um ensaio tem três publicações | Vincular, não triplicar o estudo |
| Meta-análise combina medidas sem unidade compatível | Justificar transformação/comparabilidade ou não combinar |
| Revisão exploratória termina por orçamento | Pode ser útil, sem alegar exaustividade |
| Ferramenta poupa 10 h de triagem e custa 15 h de validação | Economia líquida negativa nessa dimensão |
| Texto integral indisponível | Pendente/não recuperado, não excluir por falha técnica |
| Modelo muda silenciosamente | Suspender delegação afetada e revalidar |

Avaliar antes de mostrar resposta: capturado, parcial, perdido, indeterminado. Depois de usados em treinamento, não são desafios inéditos. Gerar variantes para novos testes.

## 6. Ficha de piloto

```text
Versão / questão / perfil / tarefas / operador / avaliador:
Baseline e desenho comparativo / referência / unidade / corpus:
Janela / orçamento / métricas / critérios / alfa e ciclos:
Marcadores e limiares materiais / acesso / desvios:
Ponto de decisão / conhecimento então / alternativas / regra:
Artefato / conclusão / achado / esforço / erros / impacto:
Pontuação do avaliador / discordância / decisão e novo teste:
```

Sem piloto real realizado nesta versão; testes da calculadora verificam implementação em escopo limitado, não desempenho de IA ou eficácia da política.
