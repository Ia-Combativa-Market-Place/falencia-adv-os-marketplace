# Índice de captura — Falência Adv-OS

Data editorial: 25/10/2026. Fontes exclusivamente oficiais: Planalto, STJ e TJDFT. Captura é prova de conteúdo servido na data, não garantia de vigência futura, revisão jurídica ou cobertura de todos os ramos da lei.

## Fontes efetivamente capturadas

| ID | Documento / bytes oficiais | URL oficial | Captura UTC | Leitura |
|---|---|---|---|---|
| L01 | Lei 11.101/2005 — redações e alterações (bruto privado, não distribuído) / 633110 | https://www.planalto.gov.br/ccivil_03/_ato2004-2006/2005/lei/l11101.htm | 2026-10-25T13:17:12.708662+00:00 | [lei-11101-2005.md](lei-11101-2005.md) |
| L02 | Lei 11.101/2005 — texto compilado (bruto privado, não distribuído) / 584055 | https://www.planalto.gov.br/ccivil_03/_ato2004-2006/2005/lei/l11101compilado.htm | 2026-10-25T13:17:14.099268+00:00 | [lei-11101-compilada.md](lei-11101-compilada.md) |
| L03 | Lei 14.112/2020 — reforma e transição (bruto privado, não distribuído) / 292307 | https://www.planalto.gov.br/ccivil_03/_ato2019-2022/2020/lei/l14112.htm | 2026-10-25T13:17:14.911528+00:00 | [lei-14112-2020.md](lei-14112-2020.md) |
| L04 | Código de Processo Civil — aplicação subsidiária condicionada (bruto privado, não distribuído) / 1691185 | https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2015/lei/l13105.htm | 2026-10-25T13:17:16.498144+00:00 | [cpc-2015.md](cpc-2015.md) |
| J01 | Publicação integral das Súmulas do STJ — uso limitado às Súmulas 29 e 361 (bruto privado, não distribuído) / 40255386 | https://www.stj.jus.br/docs_internet/jurisprudencia/tematica/download/SU/Sumulas/SumulasSTJ.pdf | 2026-10-25T13:18:13.022513+00:00 | [stj-sumulas-falencia.md](stj-sumulas-falencia.md) |
| J03 | stj-informativo-739.html (bruto privado, não distribuído) / 142261 | https://processo.stj.jus.br/jurisprudencia/externo/informativo/?livre=%40CNOT%3D019106 | 2026-10-25T13:18:13.593031+00:00 | [stj-informativo-739.md](stj-informativo-739.md) |
| J04 | stj-tema-1250.html (bruto privado, não distribuído) / 66204 | https://processo.stj.jus.br/repetitivos/temas_repetitivos/pesquisa.jsp?novaConsulta=true&num_processo_classe=2090066&sg_classe=REsp&tipo_pesquisa=T | 2026-10-25T13:18:18.751004+00:00 | [stj-tema-1250.md](stj-tema-1250.md) |

J01 contém os dois enunciados, 29 e 361: são dois itens de jurisprudência na mesma captura, não duas capturas independentes. J03 é informativo oficial; J04 é ficha oficial de repetitivo; a incorporação externa posterior acrescenta o inteiro teor de C10, com recorte literal em `jurisprudencia-verificada.md`. O PDF completo e a extração integral estão preservados somente na área privada ignorada; o plugin recebe o recorte literal dos verbetes 29 e 361. A leitura do restante da coletânea não foi alegada.

## Integridade e leitura

`manifesto-fontes.json` lista URL original/final, data, tamanho e SHA-256 dos bytes oficiais e dos derivados. HTML/PDF são cópias verbatim na área privada `_planning/falencia/context-draft/raw-grande/`, ignorada por `context-draft/.gitignore`. O TXT integral e o metadado original do PDF ficam na mesma área. O plugin contém somente leituras Markdown e índices/metadados leves: leis e páginas STJ integrais em Markdown; para súmulas, apenas os verbetes 29 e 361. Os caminhos do manifesto são relativos ao contexto; os brutos não são dependência de runtime e os links privados só funcionam no checkout de pesquisa com as capturas locais. O HTML mantém tags, estilos, remissões e tachados; ler a redação NÃO-tachada. O compilado e a versão com histórico da LRF estão ambos preservados. Em ambiguidade do derivado, conferir o bruto privado antes de citar; se ele não estiver disponível, registrar pendência de fonte e não completar por memória. Não executar scripts ou carregar recursos remotos contidos no HTML.

## Localizadores de uso

| Item | Arquivo de leitura | Linha inicial / busca |
|---|---|---|
| Sujeitos/foro | `lei-11101-compilada.md` | 25; `Art. 1º` |
| Créditos | `lei-11101-compilada.md` | 242; `Art. 7º ` |
| Classificação | `lei-11101-compilada.md` | 2118; `Art. 83.` |
| Extraconcursais | `lei-11101-compilada.md` | 2242; `Art. 84.` |
| Restituição | `lei-11101-compilada.md` | 2315; `Art. 85.` |
| Pedido | `lei-11101-compilada.md` | 2350; `Art. 94.` |
| Defesa/depósito | `lei-11101-compilada.md` | 2397; `Art. 98.` |
| Rateio | `lei-11101-compilada.md` | 2958; `Art. 149.` |
| Extinção | `lei-11101-compilada.md` | 2992; `Art. 158.` |
| Prazos | `lei-11101-compilada.md` | 4105; `Art. 189.` |
| Transição | `lei-14112-2020.md` | 2625; `Art. 5º` |
| Súmula 29 | `stj-sumulas-falencia.md` | seção `## Súmula 29`; páginas impressas 109–110 |
| Súmula 361 | `stj-sumulas-falencia.md` | seção `## Súmula 361`; páginas impressas 1189–1191 |
| Prazo do art. 8º | `stj-informativo-739.md` | 828; `O prazo de 10 (dez) dias` |
| Tema 1250 | `stj-tema-1250.md` | 191; `Tese Firmada` |

## Ausências e validade

Nenhum órgão regulador foi usado como fundamento material: liquidação especial/setorial está fora do recorte-base proposto e faltam packs próprios. Não se apresenta ausência de captura como inexistência de norma. Custas, feriados, índices, salário mínimo e câmbio não foram capturados; valores são `null` no inventário. Para leis e jurisprudência: intervalo = edição servida na captura; validade = reverificar antes de atendimento/publicação. Operação offline precisa declarar quando a atualização não ocorreu.

## Ocorrências de captura

Primeira falha direta: SCON, Súmula 29, HTTP 403; execução interrompida sem repetir a URL. Endereços institucionais de artigos 5211/5336 e 5573/5696 tiveram 404 na consulta web, sem arquivo de fonte. Fonte alternativa nova: coletânea oficial integral em PDF. Informativo e ficha de repetitivo tiveram captura própria bem-sucedida. Nenhuma falha foi convertida em evidência jurídica. O script dev-only em `_planning/falencia/capturar-fontes.py` reproduz a captura das quatro leis; não é motor do produto.

Dossiê de uso e interpretação no produto: `metodologia-falencia.md`. Os brutos e o dossiê privado de pesquisa não são dependências de runtime; em dúvida, PENDENTE DE FONTE.

Nota editorial: a duplicação de rótulo “§ 6º § 6º” no art. 83 é artefato da derivação HTML; não são dois parágrafos distintos. Em dúvida, PENDENTE DE FONTE.

## Incorporação externa conferida — 25/10/2026

- `jurisprudencia-verificada.md`: só os julgados C01–C10, com metadados, URL oficial de inteiro teor, trecho literal e síntese curta do resultado. A lista fechada do que é citável soma a eles, em arquivos próprios: Súmulas 29 e 361 em `stj-sumulas-falencia.md` (J01), Informativo 739 em `stj-informativo-739.md` (J03) e a ficha do Tema 1250 em `stj-tema-1250.md` (J04); o trecho do inteiro teor do Tema 1250 é o C10. C01 é inteiro teor na coletânea oficial; C04 é sentença, sem data de publicação processual confirmada. C07 preserva Informativo 10/06/2025 × folha do acórdão 12/06/2025; C10 preserva ficha 19/08/2026 × folha do acórdão 03/09/2026, sem eleger data de julgamento; recurso desprovido por maioria. C09: Informativo 596.
- `ctn-art-191.md:8`: art. 191 do CTN, recorte literal do Planalto. Leitura atributiva, cada fonte no seu alcance: (a) o art. 191 diz só “A extinção das obrigações do falido requer prova de quitação de todos os tributos.” — não traz “quanto aos tributos” nem regula extinção sem a prova; (b) no regime do Decreto-Lei 7.661/1945, o STJ admitiu a extinção “em menor extensão, quando atendidos apenas os requisitos da Lei Falimentar, mas sem a prova de quitação de todos os tributos” (C05, `jurisprudencia-verificada.md:81`); (c) no regime atual, o único apoio é a sentença de 1º grau C04 (TJDFT, não vinculante), que julgou extintas as obrigações pelo art. 158, VI, da Lei 11.101/2005 c/c art. 5º, § 5º, da Lei 14.112/2020, “exceto em relação a eventuais débitos tributários” (`jurisprudencia-verificada.md:65`); o trecho não diz se houve prova de quitação. Nenhum acórdão desta lista aplica o art. 191 à Lei 11.101/2005.
- `manifesto-validacao-externa.json`: complemento ao manifesto original de sete fontes, com SHA-256, URL, UTC, método e confirmação dos trechos dos dez casos e CTN. Os sete acórdãos antes ausentes foram capturados via Firecrawl (PDF); preserva-se a resposta JSON e o Markdown derivado, sem alegar SHA dos bytes PDF originais. C01/C02/C04 usam os PDFs já capturados na pesquisa `b81415a`, copiados sem alteração.

Brutos somente em `_planning/falencia/.firecrawl-validacao/raw-grande/`, ignorados pelo Git; não distribuídos nem dependência de runtime. O hash confirma o artefato indicado, não vigência ou estabilidade. Citar precedente somente no alcance do trecho literal com `arquivo:linha` física; “O que decidiu” é síntese editorial, não citação literal. As capturas anteriores e suas falhas são preservadas; esta incorporação não altera retroativamente seus resultados.
