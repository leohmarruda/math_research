# Organização de projeto de revisão de literatura

Versão 2.0 · 16/12/2026 · Convenção modular para os perfis E/I/G.

## 1. Estrutura mínima e extensões

```text
projeto/
  README.md                  # pergunta, modalidade, perfil, leitura e reprodução
  STATUS.md                  # estado atual, limites e decisões de portões
  ROADMAP.md                 # próximos incrementos, orçamento e gatilhos
  HANDOFF.md                 # transferência quando necessária
  protocolo/                 # protocolo, plano de validação, manual, emendas
  busca/                     # strings, log, sementes e exportações permitidas
  registros/                 # IDs, deduplicação, triagem, vínculos, pendências
  evidencias/                # fichas, trechos permitidos, extração, avaliação crítica
  analise/                   # scripts, modelos, dependências, resultados
  auditoria/                 # teste reservado, plano amostral, lotes, decisões
  manuscritos/               # fonte corrente por produto
  referencias/               # bibliografia e ledger de acesso
  relatorios/                # qualidade, sensibilidade, novidades, avaliação do método
  entregaveis/               # snapshots congelados
  arquivo/                   # supersedidos e histórico
```

Em E, uma ficha de questão, ledger de fontes, notas e relatório podem bastar. Não criar diretórios vazios. Arquivos licenciados ou sensíveis ficam em armazenamento autorizado separado, com ponteiro não revelador; não copiar textos ou dados pessoais por conveniência. Catálogos e estratégia são governantes reutilizáveis, não evidência do projeto.

## 2. Uma autoridade por registro

| Registro | Local sugerido | Conteúdo mínimo |
|---|---|---|
| Protocolo científico | `protocolo/protocolo.md` | versão, data, pergunta, unidade, critérios, fontes, métodos, síntese, decisões M |
| Plano de validação | `protocolo/validacao.md` | tarefa, configuração, conjuntos, referência, métricas, limiares, alfa, ciclos |
| Manual congelado | `protocolo/manual.md` | prompts, ferramentas, exceções e decisão A |
| Emendas | `protocolo/emendas.md` | anterior/novo, razão, data, exposição a dados, impacto |
| Log de busca | `busca/log.csv` | busca_id, interface, string/arquivo, filtros, data/hora, contagem, exportação, responsável |
| Registros | `registros/registros.csv` | registro_id, busca_id, metadados, duplicata_de, relatório_id, estado |
| Triagem | `registros/decisoes.csv` | ID, etapa, lote, versão, revisor/tipo, decisão, razão, data, adjudicação |
| Vínculos | `registros/vinculos.csv` | relatório_id, estudo_id, fonte do vínculo, confiança, pendência |
| Extração | `evidencias/extracao.csv` | estudo_id, relatório_id, campo, valor original, localizador, valor derivado, verificador |
| Risco de viés | `evidencias/avaliacao.csv` | estudo/desfecho_id, instrumento/versão, domínio, julgamento, justificativa, localizador, revisão |
| Auditoria | `auditoria/lotes.csv` | etapa/unidade, lote, configuração, N,n,x,K, alfa, s, M_U, regra, achados recuperados, decisão |
| Fonte/claim | `referencias/fontes.md` | fonte_id, versão, acesso, localizador, claim_id, suporte, limitações |
| Síntese | `analise/README.md` | dados/versões, comandos, ambiente, parâmetros e resultados |
| Registro cumulativo | `relatorios/decisoes.md` | portão, evidência, responsável, data, causa, lotes afetados, próxima ação |

O protocolo governa decisões prospectivas; manual governa execução; dados brutos governam o que foi observado; adjudicação governa decisões correntes; análise executada governa números; manuscrito governa prosa. Divergências são reconciliadas, não resolvidas por escolha da versão mais conveniente. IDs estáveis e relações muitos-para-muitos quando necessárias; não confundir deduplicação bibliográfica com agrupamento de estudos. Preserve versões de adjudicação.

## 3. Reprodutibilidade e proteção

Registrar versão de modelo disponível, provedor, data, parâmetros, prompt, política de combinação, parser/OCR, código, entrada e saída, falhas, custo, licença e retenção. Se modelo remoto não fixável, declarar; guardar saídas permitidas e casos de referência. Separar teste reservado de desenvolvimento por acesso e IDs; bloquear uso de rótulos reservados em ajuste. Guardar lista congelada de excluídos, método de sorteio, algoritmo, semente e IDs sorteados; a semente isolada não garante reexecução se ordem/lista mudarem. Não deixar a IA escolher amostra por conveniência.

Dados brutos imutáveis, transformação por scripts e ambiente registrado. Dados não relatados/ausentes/ambíguos têm códigos distintos. Guardar versão do conjunto, data e hashes quando permitido. Limitar acesso por papel; segredos, chaves, dados de participantes e textos não redistribuíveis não entram em logs públicos. Não apresentar anonimização como garantia se reidentificação for possível. Remoções e retenção seguem permissões e normas pertinentes.

## 4. Pacote de revisão e publicação

Congelar pacote com START_HERE (pergunta, versão, escopo e ordem), protocolo e emendas, método, evidências e resultados autorizados, código/comandos, decisões dos portões, auditoria de citações, limitações e manifesto SHA-256. Incluir somente material cuja distribuição foi autorizada. O manifesto omite a si próprio e usa caminhos relativos; verificar após extrair em diretório limpo. Correção cria nova versão e errata, não altera pacote anterior. Relato de modelo auditado não é parecer independente. Conferir requisitos atuais do veículo antes de enviar.

## 5. Manutenção e retomada

No início, verificar STATUS, ROADMAP, protocolo e decisões. Atualizar apenas mudanças. STATUS contém pergunta, perfil, fase, conclusões e limites atuais, pendências, contagens por unidade, estado de portões e última busca. ROADMAP contém tarefa, produto, critério, esforço, dependências e gatilho de retorno. HANDOFF indica arquivos mínimos, configuração, última decisão, orçamento e próximo incremento. Revalidar dependências após alteração de critério, modelo, versão de fonte ou análise. Não apagar histórico para fazer contagens coincidirem; reconciliar com exportações e adjudicações.
