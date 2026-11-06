# Cálculo de falência — métodos e limites

Métodos do inventário. H02–H05 têm scripts apenas aritméticos; os quatro casos de referência abaixo foram conferidos pelo Doc em 06/11/2026; os demais casos de ouro aguardam conferência do Doc. H01 e H06–H09 sem script, PENDENTE DE FONTE no método aberto.

| Conta | Consumidoras propostas | C1: número de saída | C2: regra e selo | C3: custo do erro | Entradas/tabelas | Prio/engine e decisão |
|---|---|---|---|---|---|---|
| H01 — prazos LRF em dias | gestão de prazos, pedido/defesa, incidentes, encerramento | sim, data-limite | ✅ regra-base LRF 7º/8º/11/98/154/159 e 189; 🟡 composição com CPC/ato/suspensão | sim, preclusão | evento, data/meio comprovados, quantidade/unidade, regime, calendário/atos | P0 / B com adaptação LRF; passa somente no subconjunto juridicamente fechado; motor genérico bloqueado |
| H02 — limiar de impontualidade | pedido/defesa | sim, valor-limite/comparação | ✅ art. 94 I: soma elegível > 40 × SM da data do pedido | sim, pedido impróprio | títulos elegíveis confirmados, data, SM oficial vigente; sem tabela capturada | P0 / próprio; regra fechada, tabela faltante impede número real |
| H03 — parcela coberta por garantia | classificação/habilitação/auditoria | sim, divisão em reais | ✅ art. 83 II/§1º/VI b: parcela até limite do bem, restante quirografário; regime novo precisa A03 | sim, crédito na classe errada | crédito reconhecido, produto da venda ou avaliação individual em bloco, regime; sem índice necessário se valores já apurados | P0 / próprio; passa no recorte aritmético após classificação humana |
| H04 — teto trabalhista/pagamento salarial | classificação/rateio | sim, parcelas em reais | ✅ arts. 83 I/VI c e 151; data-base do SM e natureza exigem confirmação | sim, recebimento/classificação errados | natureza trabalhista versus acidente, credor, período, SM aplicável, caixa; tabela ausente | P0 / próprio; cálculo condicionado; não misturar os dois tetos |
| H05 — teste quantitativo da extinção | encerramento/extinção | sim, percentual e comparação | ✅ art. 158 II: pago/base quirografária > 25%, todo ativo realizado; inciso V é hipótese distinta | sim, parecer incorreto sobre extinção | base válida > 0, total pago elegível, prova da realização do ativo; regime temporal | P0 / próprio; passa na divisão/comparação, não decide direito à extinção |
| H06 — crédito/depósito e juros | habilitação, defesa/depósito | sim, reais | 🟡 arts. 9º II/98/124 e Súmula 29 não fecham taxa, índice, capitalização e verba do caso | sim, valor errado | principal, datas, título/decisão, taxas, índice por competência, honorários fixados | P0 / A futuro; C2 não fechado, vedado código por presunção |
| H07 — rateio | auditoria de rateio | sim, reais por credor | 🟡 arts. 83/84/149 fecham precedência, não bastam para toda alocação concreta/arredondamento | sim, pagamento errado | QGC, caixa líquido, restituições, extraconcursais, reservas, decisões e créditos elegíveis | P0 / próprio futuro; não passa C2 para motor geral, só simulação aritmética rotulada |
| H08 — honorários em incidente | recursos/incidentes | sim, verba pretendida | 🟡 Tema 1250 diferencia controvérsia de valor de controvérsia de classe; equidade não é regra fechada; 7º-A §8º exclui verba em seu objeto | sim, pedido econômico errado | objeto, litigiosidade, decisão, base e percentual se fixados | P1 / D só após método fechado; equidade permanece prosa sem valor automático |
| H09 — prazos em horas/anos | gestão/alienação/extinção | sim, hora/data | 🟡 arts. 10 §10/143/158 V/159-A: unidade e marco capturados, regime concreto de contagem não fechado | sim, decadência/preclusão | ato com horário, marco correto, unidade, regime, aniversário bissexto e ato do tribunal | P0 / B ou próprio após revisão; não converter horas em dias nem anos em dias fixos |

## Conta aberta mínima

H01: identificar artigo e evento → conferir prova do marco → escolher unidade e regra do início/término/suspensão → enumerar cada data → indicar termo final condicionado, com fonte de cada ajuste. A ausência de dado material impede data conclusiva.

H02: listar somente títulos elegíveis e somar S → obter SM oficial aplicável → L = 40 × SM → testar S > L. Igualdade retorna hipótese quantitativa não atendida, sem concluir todos os requisitos do pedido.

H03: registrar valor do crédito V e limite do bem B conforme art. 83 §1º → parcela garantida = menor de V e B → saldo = V menos parcela garantida. Natureza, regime e eventual multiplicidade de garantias são decisões prévias do advogado, não adivinhadas pela fórmula.

H04: separar objeto do art. 83 I e do art. 151 → obter SM temporalmente aplicável → calcular teto pertinente → comparar parcela elegível → explicitar saldo e requisito de caixa. Sem definir natureza ou data-base, devolver fórmula.

H05: conferir que o ativo foi todo realizado → fixar base quirografária Q → se Q = 0, não dividir e exigir enquadramento jurídico → r = P/Q × 100 → comparar r > 25. É facultado ao falido o depósito da quantia necessária para atingir a porcentagem (art. 158 II); igualdade continua insuficiente. A operação não declara extinção; esta depende de hipótese legal, prova e sentença.

H06: principal + correção por método comprovado + juros por método comprovado + honorários devidos/fixados. Sem cada método e tabela, apresentar termos com `[VERIFICAR]`, sem total. H07: conferir caixa distribuível e cada precedência/reserva antes de propor qualquer fração; faltando premissa, nenhuma ordem de rateio. H08: distinguir objeto do incidente antes de aplicar critério; equidade exige decisão, não estimativa mascarada. H09: conservar unidade e eventos, sem completar data definitiva onde o método estiver aberto.

## Casos de referência resolvidos à mão

Dados inventados; o SM de R$ 1.000,00 é parâmetro de teste, nunca o valor legal vigente. Os quatro casos vêm dos casos-ouro da pesquisa e foram **conferidos pelo Doc em 06/11/2026**, na aritmética e nos parâmetros legais (art. 94 I, 40 SM; art. 83 §1º, garantia até o valor do bem; art. 83 I, teto de 150 SM com excedente ao art. 83 VI c; art. 158 II, mais de 25%). Cada bloco `json referencia` é conferido pelos testes contra o script: se o método aqui mudar, o teste muda junto.

**Aviso fixo:** a conta aberta é feita à mão. Quando ela sai sem o script ter rodado com exit 0, a entrega diz "Conta não conferida por script."

### H02 — limiar do art. 94 I

| Passo | Conta | Resultado |
|---|---|---|
| 1 | títulos elegíveis: 20.000,00 e 20.000,01 | — |
| 2 | S = 20.000,00 + 20.000,01 | 40.000,01 |
| 3 | L = 40 × 1.000,00 | 40.000,00 |
| 4 | S > L? (comparação estrita, antes de arredondar) | sim, por R$ 0,01 |

```json referencia limiar
{"dados": "inventados", "entrada": {"titulos_elegiveis": ["20000.00", "20000.01"], "sm_ficticio": "1000.00"}, "resultado": {"soma": "40000.01", "limiar": "40000.00", "supera": true}}
```

### H03 — parcela coberta pela garantia

| Passo | Conta | Resultado |
|---|---|---|
| 1 | crédito reconhecido V; valor do bem B (art. 83 §1º) | V = 100.000,00; B = 60.000,00 |
| 2 | parcela garantida = menor(V, B) | 60.000,00 |
| 3 | saldo quirografário = V − parcela | 40.000,00 |

```json referencia garantia
{"dados": "inventados", "entrada": {"credito_reconhecido": "100000.00", "produto_venda_bem": "60000.00", "regime_novo_confirmado": true, "classificacao_confirmada": true}, "resultado": {"parcela_garantida": "60000.00", "saldo_quirografario": "40000.00"}}
```

### H04 — teto do art. 83 I

| Passo | Conta | Resultado |
|---|---|---|
| 1 | crédito trabalhista comum, não acidente | 160.000,00 |
| 2 | teto = 150 × 1.000,00 | 150.000,00 |
| 3 | parcela = menor(160.000,00; 150.000,00) | 150.000,00 |
| 4 | excedente = 160.000,00 − 150.000,00 (vai a quirografário, art. 83 VI c) | 10.000,00 |

```json referencia tetos
{"dados": "inventados", "entrada": {"modo": "art83", "natureza": "trabalhista comum, não acidente", "credito": "160000.00", "sm_ficticio": "1000.00", "regime_novo_confirmado": true}, "resultado": {"modo": "art83", "teto": "150000.00", "parcela": "150000.00", "excedente": "10000.00"}}
```

### H05 — mais de 25% do art. 158 II

| Passo | Conta | Resultado |
|---|---|---|
| 1 | ativo todo realizado (prova); base quirografária Q; pago P | Q = 100.000,00; P = 25.000,01 |
| 2 | r = P / Q × 100 | 25,00001% |
| 3 | P × 100 > Q × 25? (antes de arredondar) | 2.500.001,00 > 2.500.000,00: sim |
| 4 | leitura | supera 25% só na conta; extinção depende de hipótese, prova e sentença |

```json referencia extincao
{"dados": "inventados", "entrada": {"quirografarios": "100000.00", "pago": "25000.01", "ativo_realizado": true, "regime_confirmado": true}, "resultado": {"percentual": "25.00001", "percentual_exato": "25.00001", "supera_25": true}}
```

## Registro de tabelas faltantes

| Tabela/dado | fonte | data_captura | intervalo | validade | valor |
|---|---|---|---|---|---|
| Salário mínimo para H02/H04 | ato federal oficial aplicável ainda não capturado | null | null | sem validade para cálculo | null |
| Índices/juros/câmbio H06 | fonte oficial do regime ainda não definida/capturada | null | null | sem validade para cálculo | null |
| Custas/feriados/indisponibilidades | tribunal do caso ainda não definido | null | null | sem validade para cálculo | null |

Não há tabela financeira numérica validada. Os valores usados nos casos são **parâmetros fictícios de teste**, inclusive SM, e jamais afirmações do valor legal vigente. Dados fornecidos pelo advogado exigem documento-fonte e verificação de aplicabilidade.



# Contrato dos cálculos H02–H05

Scripts independentes, somente stdlib, sem rede. Interface única: `--entrada CAMINHO` ou `--entrada -` (JSON no stdin); `--help` é gerado pelo argparse. Sem `--entrada` ou arquivo não acessível: exit 3; argumento inválido/JSON inválido: exit 2. Toda saída operacional é JSON, inclusive erros; help é texto de uso.

Envelope: objeto `ficticio` (booleano explícito), `entrada` (objeto) e, para dado real, `fonte_parametros` com `documento`, `localizador`, `confirmado: true`, `data_base`, `vigencia_inicio`, `vigencia_fim` (datas ISO, intervalo inclusivo que contém data_base). Fonte é a declaração documental do advogado, não certificação feita pelo script. Método e norma continuam em context/. Sem documento ou confirmação, fórmula aberta, sem número conclusivo. Nenhuma tabela embutida. Valores monetários são strings decimais não negativas com até duas casas, até 24 algarismos inteiros; não aceitam float, bool, NaN, Infinity, exponencial ou fração de centavo. SM deve ser positivo.

| Script | `entrada` |
|---|---|
| `calc_falencia_limiar.py` | `titulos_elegiveis`: lista de moedas; `sm_ficticio` no teste ou `salario_minimo` real; no real, `elegibilidade_confirmada: true`. Soma vazia = zero. Elegibilidade/título/protesto não são decididos pela conta. |
| `calc_falencia_garantia.py` | `credito_reconhecido`, `produto_venda_bem` (ou valor individual de avaliação em bloco previamente documentado no mesmo campo); `regime_novo_confirmado: true`, `classificacao_confirmada: true`. |
| `calc_falencia_tetos.py` | `modo: art83` ou `art151`; `credito`, SM, `regime_novo_confirmado: true`. Art83: `natureza: trabalhista comum, não acidente`; art151: `natureza: estritamente salarial`, `periodo_tres_meses_confirmado: true`, `caixa`. É uma conta por credor/trabalhador, sem rateio de caixa entre vários. |
| `calc_falencia_extincao.py` | `quirografarios`, `pago`, `ativo_realizado: true`, `regime_confirmado: true`. Base zero = exit 3 sem divisão; pago maior que base = exit 2. Não declara extinção, que exige enquadramento/prova/sentença; depósito facultado pelo art. 158 II, igualdade insuficiente. |

Exit 0 = aritmética condicionada com parâmetros, fonte, versão, memória, resultado e aviso. O campo `parametros` preserva as entradas; `parametros_usados` ecoa o envelope usado (`ficticio`, `entrada`, `fonte_parametros`). Cada script expõe `build_parser()` para auditoria por importação sem executar a CLI. Exceção imprevista vira JSON genérico e exit 2, sem traceback nem mensagem interna. Exit 2 = entrada inválida e sem resultado. Exit 3 = fórmula aberta, campos faltantes e estado específico: dado/documento do caso → PENDENTE DE PROVA; tabela/método/SM → PENDENTE DE FONTE; resultados não calculados. Premissa booleana omitida = pendência; premissa falsa = fórmula aberta sem conclusão jurídica; tipo de premissa inválido = erro de entrada. Natureza acidentária no modo art83 = exit 3, sem aplicar teto. Nenhum estado de minuta é atribuído pelo script. Toda saída passa pela revisão final única antes da entrega ao advogado.

Os arquivos golden foram extraídos/derivados dos 15 casos da pesquisa, preservados. Os quatro iguais aos casos de referência acima (H02–H05) foram **conferidos pelo Doc em 06/11/2026**; os demais **aguardam conferência do Doc**: regressão provisória, não ouro jurídico aprovado. Casos derivados trazem origem e alteração; não corrigem o gabarito para forçar teste verde. H01 e H06–H09 não têm script.

### Pendências e leitura de H05

Exit 3 preserva `estado` do JSON. Não converter falta de valor do bem/crédito, prova do ativo ou entrada do caso em falta de fonte. Se coexistir método/tabela faltante, FONTE prevalece na revisão. Em H05, `percentual` conserva casas necessárias para não exibir 25.00 em resultado ligeiramente abaixo ou acima; `supera_25` compara produtos exatos, não a apresentação. Dízimas no percentual seguem precisão Decimal de 80 algarismos; o comparador usa produtos exatos.
