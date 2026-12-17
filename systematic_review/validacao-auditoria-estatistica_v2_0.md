# Validação e auditoria estatística de exclusões assistidas por IA

Versão 2.0 · 16/12/2026 · Módulo opcional para tarefas com delegação ou alegação quantitativa. Não substitui parecer estatístico nem requisitos do método.

## 1. Alvos distintos

Defina antes de observar dados: unidade, etapa, referência humana, população-alvo, recall mínimo R (0 < R ≤ 1), perda residual máxima absoluta L (inteiro ≥ 0, se aplicável), confiança 1−α e tolerância ao impacto substantivo. Nenhum limiar é universal. Em título/resumo, positivo significa encaminhar ao texto completo (incluindo incertos); no texto completo, significa atender aos critérios. Não misturar unidades ou etapas. Registro elegível à próxima fase não equivale a estudo finalmente incluído. A auditoria não mede perdas anteriores à formação do corpus.

A validação de F5 estima desempenho de uma configuração em casos reservados; F8 limita perdas no conjunto finito efetivamente excluído. São inferências diferentes. Um padrão humano operacional pode ser falível em relação à elegibilidade substantiva. A garantia é relativa à classificação de referência assumida correta, não ao universo desconhecido de estudos.

## 2. Teste reservado de F5

Fixar métricas e limiares por tarefa. Para sensibilidade de triagem, em m elegíveis independentes e representativos, k encaminhados corretamente, use limite unilateral binomial exato (Clopper–Pearson), com nível 1−α. Para k=m>0, limite inferior α^(1/m). Com 59/59 e α=0,05, limite ≈0,9505. Com k=0, limite 0; m=0, não estimável. Com resultados agrupados por estudo ou seleção dirigida, o modelo binomial simples pode não ser válido; usar desenho/estimador correspondente ou declarar restrição. Não confundir recall do corpus piloto e da aplicação futura. Enriquecimento de positivos não estima diretamente precisão/prevalência; amostrar estratos segundo objetivos e reportar desenho. Não usar a mesma amostra reservada para ajustar e confirmar. Quando houver uma alegação conjunta de validações ou seleção entre configurações repetidamente testadas, reservar alfa por teste elegível e controlar o procedimento de seleção; não chamar cada teste isolado de garantia global.

## 3. Auditoria hipergeométrica de F8

Congele um conjunto de N registros excluídos. K positivos fora desse conjunto, completos e corretamente classificados na mesma etapa e unidade. Sorteie n sem reposição por amostra aleatória simples, independente do estado de elegibilidade. Seja M o total desconhecido de positivos entre N; X o número encontrado pela referência sem erro. Então

P(X=j|M) = C(M,j) C(N−M,n−j) / C(N,n), com suporte max(0,n−(N−M)) ≤ j ≤ min(M,n).

Defina M_U = maior inteiro M em [x,N] para o qual P(X≤x|M)>α. A distribuição é estocasticamente crescente em M (acoplamento por tornar um registro adicional positivo mantendo o mesmo sorteio), logo o conjunto não rejeitado é um intervalo até M_U. Pela inversão do teste unilateral discreto, P_M(M_U≥M)≥1−α. Não é probabilidade posterior de M. O uso de >α fixa a convenção na fronteira. Para censo, M_U=x; para n=0, M_U=N. Se a amostra não for aleatória ou a referência falhar, a interpretação deixa de valer nos termos declarados.

Antes da recuperação, recall = K/(K+M). Após recuperar todos os x positivos encontrados, recall = (K+x)/(K+M); o número de perdas residuais é M−x. No evento de cobertura M≤M_U, os limites inferiores correspondentes são K/(K+M_U) e (K+x)/(K+M_U), e as perdas residuais são no máximo M_U−x. Se denominador do limite é zero, recall indefinido: não divulgar 100%. Se K=0 e M_U>0, limite pré-recuperação é zero (quando recall verdadeiro é definido). Não há recall definido se K=M=0. Aprovação pode depender de perda absoluta zero, sem alegação de recall, se o protocolo assim fixar. Recuperar exige registrar e encaminhar de fato cada positivo.

Critérios conjuntos quando ambos foram prescritos:

- Pré-recuperação: K/(K+M_U)≥R e M_U≤L.
- Pós-recuperação: (K+x)/(K+M_U)≥R e M_U−x≤L.

Se o denominador for zero, não declarar que o critério de recall foi atingido. A equivalência algébrica pós-recuperação é M_U≤(K+x)/R−K, desde que denominador positivo. L é tolerância substantiva independente, não simplesmente o valor derivado de R. A condição de impacto na síntese é outra avaliação; nem as duas desigualdades juntas a certificam.

## 4. Planejamento prévio e exemplo

Com zero achados e referência perfeita, P(X=0|M)=C(N−M,n)/C(N,n). Para provar M_U≤m, rejeite M=m+1, isto é, P(X=0|m+1)≤α (se m<N). Escolha o menor n que satisfaz; o cálculo é monotônico em n. Se m≥N, n=0 basta para esse limite absoluto. Se m<0, meta impossível. Com m=0, n≥ceil((1−α)N). Com K>0, para zero achados e recall R, m=floor(K(1−R)/R), limitado ainda por L se houver. K é desconhecido antes da triagem: planejar cenários, não garantir tamanho. Se K=0, zero achados não demonstra recall positivo. Se n necessário quase equivale à revisão integral, preferir revisar tudo ou não delegar. Amostra planejada para zero achados não garante aprovação: outros x podem exigir revisão.

Exemplo herdado da v1.3: N=3000, n=600, K=120, α=0,05.

| x | s (ver §5) | M_U | recall antes | recall depois (recuperação integral) |
|---:|---:|---:|---:|---:|
| 0 | 1 | 13 | 0,902 | 0,902 |
| 0 | 0,9 | 15 | 0,889 | 0,889 |
| 0 | 0,8 | 17 | 0,876 | 0,876 |
| 1 | 1 | 21 | 0,851 | 0,858 |

Para R=0,95 e zero achados, m=6; n mínimo=1044. Para R=0,98, m=2; n mínimo=1895. Com K=20, n=600 e x=0, limite 20/33≈0,606. Para R=0,95 com K<19, m=0 (K positivo). Aproximação binomial 1−α^(1/n) ≈3/n para α=0,05 serve apenas para escala; usar finito para decisão. A calculadora incluída reproduz esses valores; seus testes são de software, não validação da referência ou do protocolo.

## 5. Sensibilidade humana imperfeita

Como cenário, suponha que, dados os j verdadeiros positivos sorteados, cada um seja detectado independentemente com probabilidade comum s, sem falsos positivos. Então Y|X=j ~ Binomial(j,s), P(Y≤x|M,s)=Σ_j P(X=j|M)P(Bin(j,s)≤x). Inverta a cauda em M para M_U(s). Com s=1 recupera-se §3; com s=0 não há informação e somente x=0 é compatível. Com censo e s<1, M_U pode ser maior que x. A mesma monotonicidade vale no modelo por acoplamento das detecções. O limite é condicional também a K completo/correto e x verdadeiros positivos recuperados. Use s justificado para o conjunto excluído, não uma média global sem evidência. Não estimar s da própria contagem de achados sem informação adicional. Falsos positivos, dependência, heterogeneidade e erros sistemáticos compartilhados entre humano e IA não são tratados por essa fórmula. Uma dupla revisão humana tampouco prova ausência de erro. Se o modelo não for defensável, limitar alegações ao padrão de referência operacional ou aumentar supervisão/adjudicação; não descrever análise de sensibilidade como garantia conservadora incondicional. Se s for estimado, sua incerteza exige tratamento próprio para uma garantia conjunta.

## 6. Lotes, etapas, reauditoria e confiança conjunta

Para uma família previamente definida de alegações, atribuir α_i>0 com Σα_i≤α_global (Bonferroni). A desigualdade da união não exige independência, mas cada limite precisa ser válido sob seu próprio desenho, inclusive condicionalmente ao histórico se utilizado de forma adaptativa. Não confundir confiança por lote com confiança da revisão. Para lotes disjuntos, mesma unidade/etapa, referência compatível e contagens K_i sem sobreposição, no evento simultâneo:

- total de positivos excluídos inicialmente ≤ Σ M_U,i;
- total residual ≤ Σ (M_U,i−x_i);
- recall pós-recuperação ≥ (Σ K_i+Σ x_i)/(Σ K_i+Σ M_U,i), se denominador positivo.

Um sorteio aleatório simples da união congelada permite um único limite hipergeométrico agrupado. Com amostras estratificadas, usar limites simultâneos por estrato e soma, ou método conjunto que lide com alocação desconhecida de positivos; não tratar amostra estratificada como simples nem presumir uma convolução única com totais por estrato desconhecidos. Se houver dependência de registros de um estudo, a fórmula continua descrevendo população finita de registros com rótulos fixos; não se converte em inferência por estudo.

Para várias etapas, definir família e orçamentos separadamente. Somar perdas entre etapas apenas se unidades e positivos forem alinhados, conjuntos forem disjuntos e denominador final conhecido/limitado; caso contrário relatar por etapa. Não multiplicar automaticamente recalls de título/resumo e texto completo, pois os alvos podem diferir. Nada aqui cobre perdas de busca ou estudos sem texto.

Reauditoria: congele o residual, preserve decisões humanas ainda válidas, remova registros já lidos, atualize K e N, sorteie de novo. Exemplo: após uma auditoria com x positivos recuperados, eles passam a K; não somar x outra vez. Se critérios mudaram, reavaliar pertinência das decisões anteriores. Se aceitar entre múltiplas tentativas ou examinar amostras crescentes, definir alfa por tentativa/estágio antes do resultado, ou usar procedimento sequencial com validade demonstrada. Uma nova amostra por si só não resolve multiplicidade. Em revisão viva, uma sequência α_i=α_global/2^i para i≥1 é exemplo de orçamento somável, potencialmente conservador. O código confere soma de alfas, não desenha inferência sequencial nem valida decisões adaptativas.

## 7. Outras auditorias e análise de impacto

Para extração não crítica ou justificativas, quando o método permitir, sortear estudos sem reposição e marcar cada estudo com pelo menos um erro na lista de campos predefinida. Aplicar limite hipergeométrico ao número de estudos com erro, dividir por N para taxa. Não assumir campos independentes. Campos críticos e julgamentos sujeitos a dupla revisão seguem verificação integral exigida. Falsos negativos e erros críticos demandam análise de causa, identificação de lotes dependentes e correção. Simular efeito de perdas plausíveis, incluindo estudos de grande peso e direções opostas; não interpretar cenários como correção automática de viés.

## 8. Uso da calculadora e limites

`python calculadora-auditoria.py exemplo`; `python calculadora-auditoria.py limite --N 3000 --n 600 --x 0 --K 120 --R 0.95 --s 1`; `python calculadora-auditoria.py planejar --N 3000 --K 120 --R 0.95`; `python -m unittest -v test_calculadora_auditoria.py`.

Para s=1 usa comparação de inteiros/racionais com a cauda hipergeométrica, sem aproximação de ponto flutuante no teste de aceitação. Para 0<s<1 usa SciPy com avaliação numérica, não aritmética certificada; fronteiras próximas de α são sinalizadas para verificação externa. Exige Python 3.10+; SciPy somente para s imperfeito. Busca binária em M e n; custo dos coeficientes pode ser alto em corpora muito grandes. O planejador de tamanho amostral é para s=1 e zero achados. Não implementa estimador por estudo, correção de referência humana ou análise de impacto. O código não autoriza por si só nenhuma exclusão. Conferir o plano e casos de fronteira com estatístico antes de aplicação consequencial.
