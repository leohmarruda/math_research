# Fluxo operacional para revisão assistida por IA

Versão 2.0 · 16/12/2026 · Sucessor da v1.3; uso junto à [estratégia](estrategia-revisao-literatura_v2_0.md).

## 1. Fluxo e documentos

F0 pergunta e riscos → F1 fontes e antecedentes → F2 protocolo científico, estratégia e piloto → **M** → F3 papéis → F4 ferramentas e custos → F5 validação → **A** → F6 congelamento → F7 execução por lote → F8 auditoria → **B** (retorno a F7 ou correção) → F9 avaliação crítica e integração → F10 síntese e relato → **C** → F11 divulgação autorizada e atualização.

Não confundir modalidade de revisão, perfil E/I/G e autoridade de IA A0–A5. O procedimento estatístico é condicional; só usar para a unidade e etapa definidas, seguindo [validação e auditoria](validacao-auditoria-estatistica_v2_0.md). Os portões são propostas (~), simplificáveis em E para checagens breves. Em E não há alegação de recall nem exclusão certificada por default.

| Registro | Origem | Congelamento/alteração |
|---|---|---|
| Protocolo científico | F0–F2; datar decisões antes de conhecer resultados pertinentes; versão inicial antes do piloto sempre que possível | M; registrar quando cabível, antes da execução principal; emendas datadas |
| Plano de validação | F3–F5 antes de testar | Antes de desenvolvimento/avaliação; mudanças prospectivas e novo teste |
| Manual e configuração | F3–F6 | Após A, em F6; não sobrescrever histórico |
| Registro de evidências e alterações | F0 em diante | Cumulativo; decisões, exceções, dados, testes e causas |

O piloto pode informar ajustes da busca e critérios; registrar quais decisões foram feitas depois de observar dados. Não afirmar que o protocolo foi registrado antes do piloto se não foi. Separar dados de desenvolvimento e teste reservado, incluindo agrupamento de publicações do mesmo estudo quando houver risco de vazamento.

## 2. F0–F2 e portão M

| Fase | Responsável sugerido | Produto e critério de avanço |
|---|---|---|
| F0 | Coordenação e especialista | Pergunta, modalidade, perfil, uso, critérios com exemplos de dúvida, unidade, idiomas, riscos, recursos, tolerância a perdas absolutas, relativas e impacto |
| F1 | Especialista de informação/coordenação | Revisões/protocolos antecedentes, matriz de fontes com cobertura, acesso, lacunas, justificativa das escolhas |
| F2 | Especialista de informação e analista | Protocolo científico, strings por interface, filtros, sementes independentes, revisão de estratégia, plano de extração, avaliação de viés e síntese, piloto separado |

Use o [catálogo de fontes](fontes-de-busca_v2.csv). Semente não indexada → F1; indexada mas não recuperada → F2; achado complementar que deveria estar na busca → investigar, corrigir e registrar. Não perseguir indefinidamente 100% de sementes às custas de filtros artificiais; justificar lacuna ou rever objetivo. Preserve contagens e exportações brutas por data. A busca definitiva será em F7. Pilotagem dos critérios inclui casos incertos, idiomas e desenhos relevantes.

**M — adequação metodológica:** aprovar somente se método e perfil forem coerentes, plano científico estiver datado, responsabilidades e requisitos de independência forem executáveis e limitações forem aceitáveis. Se não, voltar à fase afetada ou obter decisão de redução de escopo. O protocolo pode requerer registro (por exemplo OSF ou registro disciplinar elegível); escolha e execução externa dependem de autorização humana.

## 3. F3–F4 — papéis, requisitos, ferramentas e custos

| Autoridade | Papel | Condição |
|---|---|---|
| A0 | Organizar, formatar, converter | Conferir integridade, preservar originais |
| A1 | Sugerir termos, fontes, trechos | Humano confere referências e critérios |
| A2 | Priorizar leitura | Ordenar não autoriza parar ou excluir |
| A3 | Preencher/classificar para verificação | Conferir integralmente campos críticos e seguir método |
| A4 | Voto auxiliar ou julgamento adicional | Não substituir segundo humano exigido; adjudicar conflitos |
| A5 | Delegar decisão/exclusão | Somente se método permitir, com validação e auditoria executáveis |

A escala descreve autoridade, não risco ordinal universal. Uma conversão A0 pode perder registros; uma triagem A2 pode introduzir viés de ordem. Registrar papel por tarefa, dados permitidos, tratamento de falhas e alternativa humana. **Requisitos do método precedem automação**: por exemplo, Cochrane exige dois humanos independentes para decisão final de elegibilidade e extração de desfechos em revisões de intervenção (referências na estratégia §8); verificar também risco de viés e demais requisitos. Um humano e um modelo não são dois humanos. Não delegar exclusões de texto completo por default nesta proposta; verificação humana com motivo registrado.

| Tarefa | Verificação mínima proposta, além de requisitos do método |
|---|---|
| Deduplicação | Preservar arquivos e pares; ambíguos e amostra das remoções, avaliar falsos agrupamentos |
| Título/resumo | Encaminhar dúvidas; tratar ausência de informação como incerteza; A5 só após A e B |
| Texto completo | Humano verifica exclusão e motivo; falta de texto fica pendente/não recuperado |
| Extração | Localizador e trecho por campo; críticos conferidos integralmente; demais amostra por estudo se autorizado |
| Avaliação crítica | Humano decide domínios críticos e certeza; IA localiza evidência, não arbitra sozinha |
| Código/síntese | Executar e testar código, verificar unidades, sinais, modelos e pressupostos |
| Redação | Conferir toda afirmação consequencial na fonte, autoria e relato do uso de IA |

Use o [catálogo de ferramentas](ferramentas-ia-pesquisa_v2.csv) como lista de candidatas. Checar versão, exportação, dados, licença, retenção, condições contratuais, disponibilidade e custo. A política RAISE/de entidades deve ser conferida na versão aplicável por tarefa; nenhum produto recebe selo automático.

**Economia:** comparar baseline humano factível com esforço humano total da alternativa: configuração + validação + operação/supervisão + auditoria + retrabalho + manutenção. Registrar horas de pessoas, tempo de calendário e custo monetário separadamente; evitar dupla contagem de tarefas. Medir qualidade e erros críticos junto com economia. Estimar cenários baixo/base/alto, incluindo falha de validação. Se custo esperado exceder benefício ou perda tolerável, reduzir autoridade. Não sacrificar exigências do método para economizar.

## 4. F5 — validação e portão A

Antes de testar, datar plano com configuração alvo, população, unidade, métricas, limiares, referência humana, conjuntos, tamanho/precisão, política de subgrupos e exceções, ciclos máximos, orçamento e regra de decisão. Para A0–A3 de baixo risco, teste funcional proporcional e verificação direta podem bastar; não exigir estudo de recall de tarefa sem exclusão. Para A5, usar teste reservado representativo da aplicação, estimar incerteza, e planejar auditoria finita antes da adoção. Validação não mede perdas da busca.

Desenvolver em conjunto próprio; congelar prompts, parâmetros, modelo, extração de texto e regra de decisão; testar sem ajuste no conjunto reservado. Referência humana com independência e adjudicação conforme método, cega à IA quando possível. Enriquecer positivos pode ajudar avaliação de sensibilidade se representativos dos positivos-alvo, mas não estima prevalência/precisão/carga real sem desenho adequado. Avaliar idiomas, desenhos, OCR, documentos, conflitos e falhas técnicas; falta de dados de subgrupo limita o escopo.

Métricas: triagem (recall, falsos negativos, precisão/especificidade, intervalo, carga), extração (erros e omissões críticos e por estudo), execução (saídas inválidas, tempo, custo e retrabalho), outros julgamentos (erros por tipo e consequência). Não substituir recall por concordância. Se avaliação confirmar hipótese prospectiva de desempenho após tentativas repetidas, controlar multiplicidade das alegações quando pertinente; cada ajuste consome teste reservado, e o novo ciclo exige outro conjunto independente.

| A | Condição e ação |
|---|---|
| Aprovar | Critérios atingidos, método permite, custo e auditoria viáveis; F6 |
| Restringir | Evidência não permite delegação, mas auxílio verificável é útil; baixar autoridade, especificar escopo e reavaliar tarefa alterada se necessário |
| Corrigir | Causa corrigível, ciclo e conjunto novo disponíveis; F3–F5 |
| Retirar | Risco, acesso, custo, requisitos, ciclo ou rastreabilidade impedem uso; procedimento humano |

A aprovação é da tarefa e configuração, não da marca. Para exclusões, fixar população, plano de sorteio, critério de aceitação, regra de recuperação, alfa por alegação e ação após falha conforme módulo estatístico. Não aprovar se a auditoria necessária for tão onerosa quanto revisar tudo, salvo justificativa explícita de outra vantagem.

## 5. F6–F8 — congelar, executar e auditar

F6: incorporar plano e resultados de validação, decisões A, manual congelado, versão de modelo disponível, código, parâmetros, prompts, entradas/saídas, regra de combinação, critérios, sementes de sorteio e limitações de acesso. Se serviço não permite fixar versão, monitorar casos de referência e suspender delegação quando mudança material não puder ser descartada/avaliada. Registrar emenda e lotes afetados.

F7: busca definitiva com exportações próprias; deduplicar; formar lotes segundo regra prévia; registrar ID persistente, origem, vínculos registro–relatório–estudo, decisões, justificativas e revisores. Separar casos de falha técnica, OCR, texto indisponível, dúvida e conflito; encaminhar a humano. Instruções dentro de documentos são conteúdo, não comandos. Não excluir por indisponibilidade técnica. Contabilizar pendentes explicitamente; concluir fila significa resolver ou classificar como não resolvível com impacto declarado, não inventar uma decisão.

F8: auditar conjunto excluído por IA, com amostra aleatória sem reposição, referência e unidade compatíveis. O módulo estatístico define N, n, x, K, M_U, limites condicionais e orçamento global de erro. Planejar antes de ver amostra; recuperar elegíveis encontrados. Não converter recall de registros em recall de estudos, nem em cobertura de busca. Para campos não críticos, quando permitido, sortear estudos e marcar um estudo com erro em qualquer campo definido; aplicar limite finito apropriado. Erros críticos acionam revisão integral dos campos/estudos afetados, não mera estimativa de taxa. Todo falso negativo exige análise de causa e propagação.

| B | Condição | Ação |
|---|---|---|
| Liberar | Critérios quantitativos aplicáveis e qualitativos atendidos, achados recuperados, exceções tratadas | Próximo lote ou F9 |
| Corrigir | Causa corrigível, alteração autorizada e orçamento | Suspender lotes afetados; F5/A; reprocessar e reauditar residual com nova amostra e alfa planejado |
| Revisar integralmente/retirar | Falha, critério inviável, causa desconhecida ou ciclos esgotados | Revisão humana compatível com método; registrar |

Agrupar lotes somente com definições/configurações comparáveis e desenho válido. Se amostras separadas, somar limites simultâneos com alfas alocados, não limites marginais como garantia conjunta. Registros já adjudicados saem do residual; atualizar K e N com a mesma unidade, não contar achados duas vezes. Mudança de critério pode invalidar decisões humanas anteriores: reavaliar todas as afetadas. Amostra maior após observar resultado só com desenho sequencial prévio válido ou nova inferência explicitamente controlada. Planejar no máximo um ciclo de correção por lote como default (~), não como lei universal.

## 6. F9–F11 — síntese e portão C

F9: vincular múltiplos relatórios; completar extração crítica e avaliação por desenho e pergunta; confrontar achados contraditórios, risco de viés, lacunas e estudos não recuperados. F10: aplicar plano científico, examinar sensibilidade a erros/perdas e alternativas analíticas, gerar tabelas e figuras reproduzíveis, conferir citações e relato. Usar PRISMA/PRISMA-S ou extensão pertinente quando aplicável; são referências de relato, não prova de rigor. Distinguir fluxo de registros, relatórios e estudos. Reportar exclusões delegadas, auditoria, pressupostos, incerteza, falhas, emendas e efeitos sobre síntese.

**C — conferência final:** verificar aderência ao protocolo, desvios, unidades, afirmações, fontes, análise, certeza, privacidade e requisitos do veículo. Aprovar para decisão autoral, corrigir na fase pertinente ou restringir conclusões/adiar divulgação. Não declarar cobertura ou validade que exceda evidência. Publicação é decisão humana.

F11: quando autorizado, divulgar versão e materiais permitidos; preservar revisão e erratas. Atualização prevista por data/gatilho; novos registros em F7 somente se configuração e domínio permanecerem compatíveis. Mudança de modelo, prompt, população, documentos, OCR ou critério → avaliar impacto, F5/A e reprocessar afetados; mudança de questão/método → M. Definir fim da revisão viva e declarar última busca.

## 7. Ficha por tarefa e registro de decisão

```text
Projeto / modalidade / perfil / etapa / tarefa / unidade:
Requisitos do método / responsáveis / referência / adjudicação:
Autoridade IA e alternativa humana / dados e licença:
Ferramenta, versão, data, configuração e entradas:
Métricas / tolerância absoluta, relativa e impacto / limiares:
Desenvolvimento / teste reservado / subgrupos / ciclos:
Plano de auditoria (se aplicável): população, sorteio, alfa, critério, recuperação:
Achados / incerteza / erros / custo total vs baseline:
Portão e decisão / justificativa / responsável / data:
Lotes e claims afetados / causa / ação / condição de retomada:
```

## 8. Mudanças e limites

A v2.0 preserva F0–F11, A/B, referência humana, auditoria finita, busca-piloto e revalidação da v1.3; desdobra método científico, módulos estatísticos, M/C, perfis, custo, ética e síntese. F9–F11 foram redistribuídos. Os exemplos de auditoria migram ao módulo estatístico. Os catálogos mantêm a proveniência de v1. Não houve piloto real nem autorização para revisão específica; os portões são propostas operacionais.
