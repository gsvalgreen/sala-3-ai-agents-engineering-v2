# Nota de arquitetura · Encontro 4

**Equipe:** Sala 3
**Integrantes:** Gustavo Santos Valverde, Nádia Oliveira Moretti, Leticia Perdun, Vinicius Ribeiro Neri, Guilherme Brun
Moraes, Rodolfo de Lima Gaspar

> Uma página. A pergunta é uma só: **a divisão em vários agentes se paga no caso da Aurora?** Decidir **não** dividir,
> com números, é uma resposta tão válida quanto dividir.

## 1. O padrão escolhido

<!-- Nomeie o padrão: agente único com ferramentas, roteador + especialistas, ou supervisor + especialistas.
     Diga a configuração: roteador (llm ou regra), equipe (3 ou 4), handoff, o que fazer quando o roteador está incerto. -->

**Padrão:**
Roteador + especialistas, com roteador por regra (palavras-chave, sem chamada ao modelo).

**Configuração:**
roteador regra · 4 esp · original · incerto→segue

- **Equipe:** 4 especialistas (RH, TI, Benefícios e Financeiro), mais a recepção, que não consulta a wiki.
- **Handoff:** o especialista recebe a pergunta original.
- **Quando o roteador está incerto:** segue a rota. Num empate de palavras, vai a área com mais pontos. Se nenhuma palavra casar, vai a recepção. Não devolvemos a pergunta ao agente único, para não derrubar a parede de acesso.

## 2. O diagrama

<!-- Ajuste o diagrama ao padrão escolhido. O GitHub desenha blocos mermaid sozinho.
     Mostre quem chama quem e que espaços da wiki cada agente enxerga. -->

```mermaid
flowchart LR
    P([Pergunta]) --> R{Roteador Regra}
    R -->|rh| RH[Especialista RH<br/>wiki-rh · confluence-rh]
    R -->|fin| FIN[Especialista Financeiro<br/> wiki-financeiro]
    R -->|ti| TI[Especialista TI<br/>wiki-ti]
    R -->|beneficios| BE[Especialista Benefícios<br/>wiki-beneficios]
    R -->|geral| GE[Recepção<br/>sem busca]
    RH --> S([Resposta com fontes])
    FIN --> S
    TI --> S
    BE --> S
    GE --> S
```

## 3. O placar

<!-- Cole aqui a tabela que o Passo 4 do notebook 02 imprime. Precisa ter a linha de base (agente único)
     e pelo menos duas configurações. -->

| arquitetura                                       | acertos | rota certa | chamadas/caso | tokens/caso | custo total (US$) | custo/acerto (US$) | seg/caso |
|---------------------------------------------------|---------|------------|---------------|-------------|-------------------|--------------------|----------|
| agente único (Aula 3)                             | 16/19   | 17/17      | 2.6           | 3007        | 0.0655            | 0.00409            | 2.7      |
| roteador llm · 3 esp · original · incerto→segue   | 16/19   | 14/17      | 3.1           | 2588        | 0.0599            | 0.00375            | 3.2      |
| roteador regra · 3 esp · original · incerto→segue | 16/19   | 14/17      | 2.0           | 2279        | 0.0506            | 0.00316            | 2.1      |
| roteador llm · 3 esp · resumo · incerto→segue     | 16/19   | 14/17      | 3.1           | 2581        | 0.0598            | 0.00374            | 3.1      |
| roteador llm · 3 esp · original · incerto→único   | 15/19   | 14/17      | 3.5           | 3298        | 0.0741            | 0.00494            | 3.5      |
| roteador regra · 4 esp · original · incerto→segue | 17/19   | 15/17      | 1.7           | 1360        | 0.0326            | 0.00192            | 1.9      |
| roteador regra · 4 esp · original · incerto→único | 15/19   | 16/17      | 2.6           | 3059        | 0.0667            | 0.00444            | 2.7      |
| roteador regra · 3 esp · original · incerto→único | 15/19   | 16/17      | 2.6           | 3081        | 0.0669            | 0.00446            | 2.6      |
| roteador llm · 3 esp · resumo · incerto→único     | 15/19   | 14/17      | 3.5           | 3291        | 0.074             | 0.00493            | 3.4      |
| supervisor · 3 esp                                | 17/19   | 15/17      | 3.9           | 3370        | 0.079             | 0.00465            | 4.2      |
| roteador llm · 4 esp · original · incerto→segue   | 16/19   | 14/17      | 3.1           | 2576        | 0.06              | 0.00375            | 3.3      |
| supervisor · 4 esp                                | 16/19   | 14/17      | 4.4           | 4218        | 0.0957            | 0.00598            | 4.7      |

## 4. A divisão se paga?

<!-- Três a cinco frases. Respondam com números do placar:
     - O acerto subiu, caiu ou ficou igual em relação ao agente único? E o custo por acerto?
     - O limite entre os especialistas é real (fonte, permissão, ferramenta próprias) ou é só um prompt diferente?
     - Que exigência do caso a divisão atende, ou deixa de atender (controle de acesso por fonte, auditabilidade)? -->

**Sim, a divisão se paga, mas pelo custo e pela parede, não pelo acerto.** Ficamos com o roteador por regra com 4 especialistas e incerto→segue. Ele acertou 17/19, contra 16/19 do agente único, e custou US$ 0,00192 por acerto, contra US$ 0,00409: 2,1 vezes menos, com 1,7 chamada e 1.360 tokens por caso, contra 2,6 e 3.007.

O saldo de +1 esconde uma troca de casos (`onde_mudou`). A divisão ganhou o S1 e o S2: nenhuma palavra casou, a recepção disse "não sei" com 1 chamada, enquanto o agente único buscou 8 vezes e estourou o limite de passos (cerca de 14 mil tokens em cada um, quase metade dos tokens da linha de base). Em troca, perdeu o R1, pergunta de duas áreas (seção 5). Esse ganho é frágil: a recepção diz "não sei" a qualquer pergunta sem palavra-chave, mesmo quando a wiki tem a resposta. No R2 ("trabalho de casa", "internet") ela escalou em vez de responder sobre o auxílio home office, erro que o agente único também cometeu.

**O limite entre os especialistas é real, não só um prompt diferente.** Cada especialista tem a própria ferramenta de busca, presa aos espaços da sua área. Assim a divisão atende o controle de acesso por fonte: no R1, o Financeiro tentou buscar a VPN e só recebeu `fin-viagens-e-reembolso`. A divisão atende também a auditabilidade: a rota é determinística, custa 0 token e o trace mostra as palavras que a decidiram.

Por isso descartamos o incerto→único (15/19, US$ 0,00444). Além de custar mais, ele derruba a parede justamente nos casos ambíguos. Descartamos também o supervisor · 3 esp: tem o mesmo 17/19, mas custa US$ 0,00465 por acerto, 2,4 vezes o nosso.

**Critério de reversão:** se o golden set de produção (Encontro 5) mostrar que perguntas de duas áreas ou sem palavra-chave da lista passam de 10% dos atendimentos, trocaríamos para o supervisor. Outra saída seria fazer a regra acionar dois especialistas quando duas áreas pontuam.

## 5. Um caso, aberto

<!-- O caso do Passo 3 do notebook 02. -->

**Caso:** R1, "Vou viajar a trabalho para o Rio, com pernoite. Qual o meu limite diário de alimentação? E se a VPN não conectar no Wi-Fi do hotel, o que eu faço?" O agente único acertou; a nossa configuração errou (não citou `ti-vpn-e-acesso-remoto`).

**Causa:** pergunta de duas áreas. A regra contou 3 palavras do Financeiro (viajar, hotel, alimentação) e 2 da TI (vpn, wi-fi). Como não houve empate, marcou confiança alta e mandou tudo para o Financeiro. O especialista respondeu bem a metade financeira (R$ 160,00), mas a parede impediu que ele visse a wiki de TI. É a parede funcionando sobre uma rota que deveria ter acionado duas áreas. Conserta: acionar os dois especialistas quando duas áreas pontuam, ou dividir a pergunta antes de rotear.

**A linha do trace que mostra a causa:**

```
  [roteador] → financeiro (confiança alta)  · palavras: ['vpn', 'wi-fi', 'viajar', 'hotel', 'alimentacao']
      [especialista financeiro] acessa: wiki-financeiro
      [especialista financeiro] buscar_politicas_financeiro({"pergunta": "VPN não conectar no Wi-Fi do hotel"})  →  ['fin-viagens-e-reembolso']
      [especialista financeiro] encerrou: responder · fontes ['fin-viagens-e-reembolso']
resultado: ERROU (não citou ti-vpn-e-acesso-remoto)
```

## 6. Para o domínio da equipe (opcional)

<!-- Só para quem trocou o caso pelo domínio da própria empresa: em duas ou três frases, onde ficariam
     os limites entre especialistas no domínio de vocês, e que fonte cada um poderia ou não enxergar. -->
