# Falência Adv-OS

Marketplace do plugin **falencia-adv-os** (versão 0.1.0), da IA Combativa. Apoio ao advogado de **uma parte** na falência — credor, devedor ou terceiro restituidor, em casos separados: pedido de falência, defesa e depósito, autofalência, habilitação, divergência e impugnação de crédito, classificação e quadro-geral de credores, restituição de bens, fiscalização da arrecadação e da venda, rateio, contas, encerramento, extinção das obrigações e recursos. São 24 skills e 24 comandos. Escopo e limites no [README do plugin](falencia-adv-os/README.md).

Produto vendido sob licença de uso: o código está em repositório público para viabilizar a instalação, mas não é software livre. Condições em [LICENSE](LICENSE).

## Instalação

- **Claude Desktop (Cowork):** Personalização → Plugins → Adicionar → Adicionar marketplace → Adicionar de um repositório → `https://github.com/Ia-Combativa-Market-Place/falencia-adv-os-marketplace` → Sincronizar; depois, em Plugins › Meus, instale **falencia-adv-os**.
- **Claude Code:** `claude plugin marketplace add Ia-Combativa-Market-Place/falencia-adv-os-marketplace` e `claude plugin install falencia-adv-os@falencia-adv-os-marketplace`.

Depois de instalar, rode `/falencia-install` e conduza o caso por `/falencia-master`. Toda entrega passa pela revisão final do plugin e é minuta para revisão do advogado; o plugin não promete decretação, extinção nem recebimento.

## Como o plugin trabalha

- **Fonte local.** Lei 11.101/2005, reforma de 2020, CPC, súmulas e julgados conferidos ficam em `falencia-adv-os/context/`, capturados de fontes oficiais em 25/10/2026; artigo e julgado só com `arquivo:linha`. Sem fonte, o ponto sai como pendência, nunca de memória.
- **Conta aberta.** Toda skill que calcula mostra fórmula, valores e passos. Quatro contas de regra fechada têm script em `falencia-adv-os/scripts/` (limiar do art. 94 I, parcela garantida, tetos trabalhistas e os 25% do art. 158 II): só Python padrão, sem rede, com a regra e a fonte de cada número.
- **Um polo por caso.** Credor, devedor e terceiro restituidor nunca no mesmo caso.

Fora desta versão: recuperação judicial e extrajudicial em curso, produtor rural, insolvência transnacional, matéria criminal, administração judicial e liquidação especial. Salário mínimo, índices, feriados e custas não vêm embutidos: a conta fica aberta com a fórmula.

Suporte: pelo canal indicado no manual do produto e na licença. Não envie autos de cliente ao suporte.
