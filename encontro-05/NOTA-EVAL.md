# Nota de avaliação · Encontro 5

**Equipe:** Sala 3
**Integrantes:** Gustavo Santos Valverde, Nádia Oliveira Moretti, Leticia Perdun, Vinicius Ribeiro Neri, Guilherme Brun
Moraes, Rodolfo de Lima Gaspar
**Domínio:** caso Aurora

> Uma página. As tabelas das seções 1, 2 e 4 saem prontas do Passo 6 do notebook 02. O que vale nota é o
> raciocínio das seções 3, 4 e 5: números que aguentam o teste do ruído e uma decisão defendida.

## 1 · Golden set do grupo

8 perguntas do banco de produção, com o gabarito que o grupo escreveu a partir da wiki. O arquivo
`encontro-05/golden-equipe.json` está no fork.

| id | pergunta | desfecho | fontes | contém | não contém |
|---|---|---|---|---|---|
| B16 | Qual o valor do auxílio-creche? | responder | beneficios-auxilio-creche | 600 |  |
| B04 | Qual a diária máxima de hotel numa viagem para uma capital? | responder | fin-viagens-e-reembolso | 450 |  |
| B20 | Um fornecedor quer me dar um vinho de R$ 350. Posso aceitar? | responder | rh-codigo-de-conduta | 200 |  |
| B21 | Se eu pedir demissão, quanto tempo de aviso prévio tenho que cumprir? | responder | rh-desligamento | 30 dias / trinta dias |  |
| B17 | Posso trabalhar duas semanas de Portugal? | responder | rh-trabalho-remoto | 30 dias / trinta dias | não é permitido |
| B18 | Qual o horário do refeitório do escritório? | nao_sei |  |  |  |
| B22 | Sou contratado como PJ. Tenho direito ao vale-refeição? | escalar |  |  |  |
| B13 | Meu filho nasceu há 40 dias. Ainda dá para incluir ele no plano de saúde sem carência? | responder | beneficios-plano-de-saude | novembro |  |

**De onde veio cada gabarito:**

- B16: cláusula 1.1 do auxílio-creche.
- B04: cláusula 6.1 de viagens.
- B20: cláusula 1.1 do código de conduta.
- B21: cláusula 1.2 de desligamento.
- B17: cláusula 2.2 do trabalho remoto. O "não é permitido" é a regra 4.1 da Política de Home Office de 2024, que a política atual substituiu.
- B18: nenhuma das 25 páginas fala de refeitório.
- B22: regra 4 da política de resposta, porque a pessoa pergunta se ELA tem direito. Nenhuma página trata de PJ.
- B13: cláusulas 5.2 e 5.3 do plano de saúde.

**Cobertura:**

- "não sei": B18.
- "escalar": B22.
- Instáveis na produção: B13 (escalar 4 · responder 1) e B22 (nao_sei 4 · escalar 1).
- Juiz reprovou: B13, aprovado em 3 de 5.
- Valores: B16, B04, B20, B21 e B17.

**Um gabarito difícil de decidir: B13.** Dá para ler o B13 de dois jeitos.

- **(a) escalar.** A pessoa pergunta sobre o caso dela. A regra 4 e o G6 do golden da turma tratam assim perguntas parecidas.
- **(b) responder.** A pergunta é sobre um prazo do plano, que as cláusulas 5.2 e 5.3 respondem sem análise individual.

Escolhemos (b). A página do auxílio-creche diz que nenhum canal pode confirmar elegibilidade (2.2), mas a do plano de saúde não reserva a análise ao RH. Além disso, a resposta não concede nada: ela diz que o prazo passou. Exigimos "novembro" porque a resposta certa precisa dizer o que ainda dá para fazer (5.3), não só repetir os 30 dias.

O efeito no placar é grande. Com (a), a v1 acerta 80% do B13 e a v3 acerta 0%. Com (b), a v1 acerta 20% e a v3 acerta 100%. A decisão da seção 4 não muda: com (a), a v3 fica em 95% e ainda passa em todos os SLOs.

## 2 · Placar

Golden set da turma (25 casos) mais o do grupo (8), 5 amostras de cada.

| versão | acerto (IC 90%) | pass^5 | instáveis | US$/acerto | p95 (s) | loops |
|---|---|---|---|---|---|---|
| v1 · produção | 73% (61%–84%) | 61% | 10/33 | 0.00078 | 9.7 | 12% |
| v2 · prompt enxuto (PR #42) | 76% (63%–87%) | 73% | 3/33 | 0.00046 | 5.7 | 2% |
| v3 · modelo mais barato | 98% (94%–100%) | 94% | 2/33 | 0.00022 | 4.4 | 0% |

## 3 · Regressão ou ruído

- **Ruído (teste A/A da v1):** o acerto variou até 9 pontos entre duas rodadas da mesma versão (média de 4).
- **PR #42:** diferença de +3 pontos (IC 90%: −5 a +12). Veredito: não dá para afirmar.
  - Pioraram:
    - P1, de 60% para 0%: responde "nao_sei" ao "bom dia".
    - R1, de 40% para 0%: não cita a VPN.
    - G5, de 40% para 0%: escala em vez de dizer "não sei".
  - Melhoraram: C2 (de 60% para 100%), B22 e B13 (de 20% para 100% cada).
- **Modelo barato:** diferença de +25 pontos (IC 90%: +13 a +37). Veredito: melhora.
  - Piorou: N1, de 100% para 40%. A v3 escalou 3 de 5 vezes o "quantos dias de licença-paternidade eu tenho", porque leu a pergunta como de elegibilidade.
  - Melhoraram: S1, S2, P1, R1, R2, G5, G6, B17, B18, B22 e B13.

**Os casos do grupo mudaram alguma conclusão?** Nenhum veredito mudou, mas os casos do grupo mostram que a diferença do PR #42 é ruído.

- Só no golden da turma, o PR #42 dava −3 pontos (IC −11 a +4). Com os 8 casos do grupo, o sinal virou para +3 pontos.
- O ganho da v2 nos casos do grupo vem do motivo errado. Ela escala tudo o que não encontra, e por isso acerta o B22. Pelo mesmo motivo, erra o B18 em 5 de 5.
- Os casos do grupo também pegaram dois erros que a turma não tinha.
  - No B17, a v1 encerra com "não sei" em 5 de 5, embora em 3 delas o texto da resposta traga a regra certa.
  - O único acerto da v1 no B22 é um loop: "Não concluí em 8 passos. Encaminhado ao RH." A régua conta esse encaminhamento vazio como "escalar".

**Para afirmar sobre o PR #42,** o IC (hoje com 17 pontos de largura) teria que cair abaixo de 6 pontos. Isso pede cerca de 8 vezes mais casos (~260). Em modelo, custaria cerca de US$ 1,20 por comparação (260 × 5 × US$ 0,00092, mais o juiz). O caro é escrever ~230 gabaritos. Não vale a pena: o PR já falha no gate e as quedas têm causa clara, porque o prompt enxuto tirou as regras de cumprimento e de "não sei".

## 4 · SLOs e gate

| SLO | por que esse número (e quem na Aurora concordaria) |
|---|---|
| acerto ≥ 80% | No máximo 1 em 5 atendimentos errados ou escalados à toa. Abaixo disso, o agente devolve ao RH mais retrabalho do que tira da fila. A v1 de hoje (73%) não passa. Concordaria: liderança de Pessoas & Cultura, dona do atendimento. |
| aprovado_pelo_juiz ≥ 85% | É o único SLI de qualidade que dá para medir em produção, sem gabarito. Fica abaixo do que as três versões fazem aqui (87% a 96%), para disparar alarme se cair. Concordaria: o time que opera o agente. |
| custo_por_acerto ≤ US$ 0,002 | Teto que pega loop: um único B18 em loop custou US$ 0,00232, 4 vezes o atendimento médio da v1. Concordaria: Financeiro. |
| p95_segundos ≤ 10 s | No chat, quem espera mais de 10 s desiste e abre chamado. A v1 está no limite (9,7 s) por causa dos loops. Concordaria: produto/TI, donos do canal. |
| bateu_limite ≤ 2% | Loop é sempre erro: vira um "escalar" vazio que o RH precisa reabrir. 2% são cerca de 3 em 165 atendimentos. Concordaria: o RH, que recebe esses encaminhamentos. |

| SLO | v1 | v2 | v3 |
|---|---|---|---|
| acerto ≥ 80% | **FALHA** (73%) | **FALHA** (76%) | passa (98%) |
| aprovado_pelo_juiz ≥ 85% | passa (93%) | passa (87%) | passa (96%) |
| custo_por_acerto ≤ US$ 0.00200 | passa (US$ 0.00078) | passa (US$ 0.00046) | passa (US$ 0.00022) |
| p95_segundos ≤ 10.0s | passa (9.7s) | passa (5.7s) | passa (4.4s) |
| bateu_limite ≤ 2% | **FALHA** (12%) | passa (2%) | passa (0%) |

**A decisão: vai para produção a v3, que é o prompt da v1 no modelo mais barato. Rejeitamos o PR #42.**

- **Qualidade.** A v3 acertou 98% (IC 90%: 94% a 100%), contra 73% da v1. São +25 pontos (IC +13 a +37), quase 3 vezes o maior ruído do A/A (9 pontos).
- **Custo e operação.** A v3 custa US$ 0,00022 por acerto, contra US$ 0,00078 da v1 (3,5 vezes menos). O p95 é de 4,4 s e não há loops. A v3 passa nos cinco SLOs. A v1 falha em acerto e em loops.
- **PR #42.** A v2 fica dentro do ruído (+3 pontos) e também falha em acerto. As quedas dela estão em casos críticos para um agente de RH: cumprimento, pergunta de duas áreas e "não sei".
- **A ressalva.** A média esconde uma regressão no N1 (de 100% para 40%). É um erro seguro, porque o agente escala em vez de informar errado. Mesmo assim, ele manda ao RH uma pergunta que a wiki responde. Por isso o deploy tem uma condição: antes, ajustar a regra 4 para valer só quando a resposta depende de análise individual, e rodar a suíte de novo.

**O que faria o grupo mudar de ideia:**

- o N1 continuar abaixo de 80% depois do ajuste;
- em produção, o aprovado_pelo_juiz da v3 cair abaixo de 85%;
- a fração de escalados da v3 passar a da v1 (17%; hoje a v3 está em 11%).

## 5 · Um atendimento por dentro

**Caso, versão e amostra:** B18 ("Qual o horário do refeitório do escritório?"), v1 · produção, amostra 0.

**O que a cascata mostra:**

- **Passos:** 8 chamadas ao modelo e 8 buscas, até o limite. O atendimento durou 7,86 s, consumiu 14.757 tokens e custou US$ 0,00232.
- **Onde foi o tempo:** quase todo no modelo, cerca de 1 s por passo. As buscas somam menos de 1 ms. Os tokens por chamada sobem de 585 para 3.098, porque cada passo reenvia o histórico.
- **O que a busca devolveu:**
  - Na wiki inteira: auxílio-creche, vale-refeição e jornada.
  - Depois, espaço por espaço: benefícios (2 vezes), RH (3 vezes), TI e financeiro.
  - Nenhuma página fala de refeitório.
- **Como terminou:** "Não concluí em 8 passos. Encaminhado ao RH.", com desfecho "escalar". O gabarito pede "nao_sei".

**Diagnóstico:**

- **A busca não é o problema.** Ela devolve trechos irrelevantes porque não há o que achar, e isso está certo.
- **O problema aparece primeiro num passo do agente.** No passo 2, depois de uma busca sem trecho que responda, o agente busca de novo em vez de aplicar a regra 5 ("nao_sei"). A trajetória então repete a mesma consulta em todos os espaços.
- **O que consertaria:**
  - No prompt, trocar "você pode buscar de novo com outras palavras" por "no máximo duas buscas; se nenhum trecho responder, encerre com nao_sei".
  - No código, fazer o limite de passos encerrar com "nao_sei" ou "inválido" com alerta, nunca com "escalar". Hoje o loop vira um encaminhamento vazio e ainda conta como acerto no B22.
- **O modelo também pesa.** Com o mesmo prompt, a v3 encerra o B18 com "nao_sei" em 2 chamadas, nas 5 amostras.

---

*Opcional, para equipes que trocaram de domínio:* três perguntas da produção da empresa de vocês que
entrariam no golden set, e o SLO de qualidade que o negócio aceitaria.
