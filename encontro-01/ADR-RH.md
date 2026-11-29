# Agent Decision Record — [nome da equipe]

**Caso:** Dúvidas Internas do Colaborador
**Data:** 29/10/2026 · **Integrantes:** Gustavo Santos Valverde, Nádia Oliveira Moretti, Leticia Perdun, Vinicius Ribeiro Neri, Guilherme Brun Moraes, Rodolfo de Lima Gaspar
**Status:** proposta

## 1. Contexto

A Aurora Tecnologia quer um assistente que responda dúvidas de colaboradores sobre RH, TI e Benefícios
com base em 12 documentos de política interna. Toda resposta precisa citar os documentos que a sustentam,
dizer "não sei" quando a informação não existe ou os documentos se contradizem, e nunca decidir sozinha
se alguém tem direito a um benefício: essa análise é do RH. O volume de perguntas é alto e repetitivo,
então custo por pergunta e tempo de resposta importam, e o corpus tende a crescer.

**Ação irreversível do caso:** confirmar a um colaborador que ele é elegível a um benefício. Por extensão,
informar com segurança um valor ou prazo errado (ex.: o prazo de 30 dias para incluir um recém-nascido no
plano de saúde), porque o colaborador age com base na resposta e o prazo perdido não volta.

## 2. Alternativas consideradas

Números do Hands-on 1 (mesmos 10 casos)
* Modelo `gpt-5.4-mini` (US$ 0,75 / 4,50 por milhão de tokens):

| Arquitetura        | Acertos | Custo total | p50    | p95    | Custo por acerto | Variou entre execuções? |
|--------------------|---------|-------------|--------|--------|------------------|-------------------------|
| A · Prompt único   | 8/10    | US$ 0.02121 | 1.13 s | 1.86 s | US$ 0.00265      | —                       |
| B · Workflow       | 8/10    | US$ 0.01006 | 1.74 s | 2.79 s | US$ 0.00126      | —                       |
| C · Agente em loop | 8.0/10  | US$ 0.02087 | 2.15 s | 2.79 s | US$ 0.00261      | 3 de 10 casos           |

**Onde cada uma errou, e por quê:**

* **A** errou o c07 mesmo recebendo todos os documentos: não percebeu o conflito (R$ 45 × R$ 42) e respondeu
  o valor mais recente. Errou também o c03, escalando uma pergunta de prazo como se fosse de elegibilidade.
* **B** errou o c07 porque a busca em `beneficios` não traz o guia de integração (de RH), então o conflito
  nunca chega ao modelo; e o c10 porque busca num tema só e não citou `beneficios-plano-de-saude`.
* **C** errou o c07 nas 3 repetições: buscou só em `beneficios`. Variou em c01 e c10 (respondeu
  "não sei" por excesso de cautela) e em c05 (resposta em texto, fora do contrato).

## 3. Decisão

Escolhemos a arquitetura B (workflow determinístico): empata em acertos com A e C e custa metade por acerto.

**Escopo de autonomia:** o sistema decide sozinho apenas o tema da pergunta e redige a resposta a partir dos
documentos recuperados, citando as fontes. Não decide elegibilidade: perguntas de "tenho direito?" vão
direto ao RH, sem chamar o modelo. Quando não há documento, responde "não sei".

**Critério de parada** (se houver agente): não se aplica a B. Para o agente testado usamos no máximo 5 passos
(chamadas ao modelo) por pergunta; nos testes ele usou 2 na maioria dos casos e no máximo 3 (c08, c10).

## 4. Trade-offs assumidos

* **Perguntas que cruzam temas.** B busca em um tema só, então erra conflitos entre áreas (c07) e perguntas
  multi-passo (c10). O pior caso é o c07: B responde um valor com segurança em vez de "não sei".
  Aceitamos esse risco em troca de custo menor e comportamento previsível, e mitigamos dentro do workflow
  (ex.: para perguntas de valores de benefícios, buscar também nos documentos de RH; revisar o corpus para
  eliminar o conflito do vale-refeição).
* **Latência.** B faz duas chamadas (classificar + responder), então o p50 é maior que o de A.
* **Explicabilidade.** Ganhamos: o caminho de cada resposta é fixo e fácil de auditar, ao contrário do agente,
  que variou em 3 de 10 casos entre execuções.

## 5. Critério de reversão

Migrar para o agente em loop (C) se, em 3 repetições nos casos de teste, C superar B em pelo menos 2 acertos
com custo por acerto abaixo de US$ 0.0030. Reavaliar a arquitetura se B cair abaixo de 8/10 acertos, ou se,
com o corpus ampliado, mais de 20% das perguntas exigirem documentos de mais de um tema.
