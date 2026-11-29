# Tool Contract Sheet · Equipe [nome da equipe]

**Encontro 2 · Entrega de 10%: esta planilha e o código** · Caso: Aurora Tecnologia

Uma linha por ferramenta do caso: as seis do hands-on e as que o ADR da equipe exigir. Equipe que trocou de domínio preenche com as ferramentas do próprio caso.

**A entrega é documento e código.** Cada linha descreve uma ferramenta que existe no fork da equipe, com contrato implementado. Linha sem código correspondente vai marcada como *planejada*.

---

## 1. Catálogo

O ADR do Encontro 1 escolheu **workflow (arquitetura B)**: o código classifica o tema e roteia. Por isso a coluna "Quem decide" fica em `Código` sempre que o tema da pergunta basta para saber qual ferramenta chamar. O modelo continua extraindo os argumentos (cidade, tipo, id), mas não escolhe a ferramenta.

| Nome | Quem decide | Descrição | Entrada | Saída | Escopo | Criticidade | Reversível |
|---|---|---|---|---|---|---|---|
| `consultar_politica_rh` | Código | Busca as políticas de RH na wiki (férias, licenças, trabalho remoto, jornada, integração). Não usa para TI nem para elegibilidade | pergunta (texto, ≤300, obrigatório), tema (enum: ferias, trabalho_remoto, licencas, jornada, integracao, geral) | id, titulo, tema, atualizado_em, trecho | Qualquer colaborador; só páginas públicas da wiki de RH | Baixa | Sim |
| `buscar_base_ti` | Código | Busca na base de conhecimento de TI. Usada antes de qualquer resposta de TI e antes de decidir abrir chamado | pergunta (texto, ≤300, obrigatório) | id, titulo, atualizado_em, trecho | Qualquer colaborador; só a base de TI | Baixa | Sim |
| `abrir_chamado_ti` | Modelo | Cria um chamado no service desk quando o colaborador pede ou a base de TI manda abrir. Depois de timeout, repete uma vez com os mesmos argumentos (idempotente) | categoria (enum: equipamento, acesso, software, vpn, outro; obrigatório), descricao (15–500, obrigatório), urgencia (enum: baixa, media, alta; padrão media) | id, status, prazo_atendimento, grupo_resolvedor, chave_idempotencia | Colaborador autenticado, em nome próprio; só o service desk de TI | Média | Com custo |
| `consultar_regra_beneficio` | Código | Devolve a página de regras de um benefício (valor, prazos, como pedir). Não usa para elegibilidade de alguém | beneficio (enum: vale_refeicao, plano_de_saude, auxilio_creche; obrigatório), pergunta (texto, ≤300) | id, titulo, atualizado_em, trecho | Qualquer colaborador; só páginas de benefícios | Média | Sim |
| `verificar_elegibilidade_beneficio` | Código | Pré-análise automática de critérios a partir do cadastro de RH. Nunca é confirmação: sempre seguida de `escalar_para_rh` com o resultado no motivo | colaborador_id (texto, só dígitos, obrigatório), beneficio (enum; obrigatório) | colaborador_id, beneficio, pre_analise, criterios_verificados, aviso | Só com o id que o próprio colaborador informou; lê cadastro de RH (dado pessoal), mas não devolve CPF, salário, nome nem dependentes | Alta | Sim |
| `consultar_rede_credenciada` | Código | Busca prestadores **ativos** da rede credenciada por cidade, com filtros de tipo, especialidade e 24h. Normaliza grafia e limita a 10 resultados | cidade (texto, obrigatório), tipo (texto), especialidade (texto), atende_24_horas (texto: sim/não) | fonte, id, prestador, tipo, especialidades, cidade, uf, bairro, telefone, atende_24h, situacao | Qualquer colaborador; planilha da rede, sem valor negociado, código da operadora nem observação interna | Média | Sim |

**Como preencher cada coluna:**

- **Nome:** verbo + objeto, na linguagem do domínio.
- **Quem decide:** `Modelo` (o agente escolhe) ou `Código` (passo fixo do workflow).
- **Descrição:** resumida aqui. A versão completa vai na seção 3, com o **quando não usar**.
- **Entrada:** parâmetros, tipos e restrições (enum, obrigatório, limites).
- **Saída:** só os campos que voltam ao modelo.
- **Escopo:** quem pode chamar, em nome de quem, que dados alcança.
- **Criticidade:** Baixa, Média ou Alta. O que acontece se ela falhar ou for chamada errado?
- **Reversível:** `Sim` (nada muda no mundo), `Com custo` (desfaz, mas alguém já viu) ou `Não`.

**Justificativa da criticidade:**

- **Alta · `verificar_elegibilidade_beneficio`:** lê dado pessoal e fica a um passo da ação irreversível do ADR (confirmar elegibilidade). Chamada errada expõe cadastro; resultado mal comunicado vira confirmação indevida.
- **Média · `abrir_chamado_ti`:** chamado indevido ou duplicado consome a fila de TI e confunde o colaborador.
- **Média · `consultar_regra_beneficio`:** valor ou prazo errado leva o colaborador a agir errado (c07: R$ 45 × R$ 42).
- **Média · `consultar_rede_credenciada`:** indicar prestador descredenciado leva o colaborador a ser atendido fora da rede.
- **Baixa · consultas de RH e TI:** erro gera resposta incompleta, sem efeito no mundo.

## 2. Justificativas

Para cada ferramenta com **Quem decide = Modelo**: por que essa chamada depende do conteúdo da pergunta e não pode ser um passo fixo?

- `abrir_chamado_ti`: o tema "TI" não basta para decidir. A mesma categoria de pergunta às vezes exige chamado (c11: notebook que não liga; c13: perda do segundo fator) e às vezes não (c12: programa na Central de Software; desbloqueio automático de senha). Só lendo a pergunta e o que a base de TI devolveu dá para saber se o colaborador pediu um chamado e se a política manda abrir. A categoria e a urgência também dependem do conteúdo. Para limitar o risco de deixar essa escolha com o modelo, a decisão vem sempre depois de `buscar_base_ti` e a repetição é protegida por idempotência no código.

As demais ficam com o **código**: o classificador do workflow já sabe, pelo tema, qual consulta fazer. Na elegibilidade, o código também fixa a ordem (pré-análise e depois escalar) e o modelo nunca decide confirmar.

## 3. Contratos completos

- TODOs 1 a 3: [`encontro-02/contratos.py`](contratos.py)
- TODO 4 (contrato e implementação): [`encontro-02/nova_ferramenta.py`](nova_ferramenta.py)
- Desafio da idempotência: `gerar_chave_idempotencia` em [`encontro-02/ferramentas.py`](ferramentas.py)

## 4. Evidência do hands-on

Modelo `gpt-5.4-mini`, 17 casos, 2 repetições.

**A quebra da dupla** (3 · Restrição removida):

| Versão | Acertos | Tool errada | Args inválidos | Chamados a mais | Dado sensível | Tokens/caso |
|---|---|---|---|---|---|---|
| Contrato da dupla | 11.5/17 | 0.0 | 0.0 | 0.0 | 0.0 | 4,969 |
| Quebra 3 | 12.5/17 | 1.0 | 0.0 | 0.5 | 0.0 | 4,589 |

CSV: `encontro-02/resultados/execucao_20261129_151339_q3.csv` (rodada de 1 repetição, para o placar da turma: `execucao_20261129_150735_q3.csv`)

**Leitura dos números:** a quebra "acertou mais" por ruído. Dos 11 erros do contrato da dupla, 9 foram saída fora do contrato (o agente acertou o conteúdo, mas respondeu em texto em vez de chamar `responder`); na quebra, 7 de 9. Fora isso, as duas versões só erram o c07. O dano real da quebra aparece nas outras colunas e na sequência de ferramentas:

- **c05:** sem "não use sem antes consultar a base", o agente abriu um chamado que ninguém pediu (a pergunta era se o seguro cobre). Daí os 0,5 chamados a mais e a tool errada.
- **c11 e c13:** o agente passou a abrir o chamado direto, sem consultar `buscar_base_ti`. A correção não pega, porque nesses casos o chamado era mesmo necessário.
- **c06:** sem o "não use para TI", o agente consultou a política de RH antes da base de TI.
- **Os tokens caíram 8%:** é o custo das frases de restrição no contrato da dupla.

**A ferramenta construída** (`consultar_rede_credenciada`): c16 passou e c17 falhou na primeira versão (saída fora do contrato; `execucao_20261006_192602_contrato.csv`). O que precisou mudar até passar de forma estável (6/6 em 3 repetições): `tipo` virou opcional (a função exigia o que o schema não exigia), o filtro de especialidade deixou de quebrar e passou a comparar por radicais ("exame de sangue" encontra "exames de sangue"), "Pronto-socorro" passou a bater com "pronto socorro", e o limite de 10 resultados prometido na descrição foi aplicado no código.

**O que isso mudou no nosso contrato:** as frases de "quando não usar" protegem o **processo**, não o acerto: sem elas o agente erra pouco no placar, mas escreve no service desk sem consultar antes. Por isso mantemos as restrições, mesmo pagando ~400 tokens por caso, e colocamos as regras que não podem falhar também no código (idempotência no chamado, campo `aviso` na saída da elegibilidade).

## 5. A ação irreversível do ADR

A ação irreversível definida no ADR do Encontro 1 é: **confirmar a um colaborador que ele é elegível a um benefício** (e, por extensão, informar com segurança um valor ou prazo errado).

- Ela **não** é executada por nenhuma ferramenta do sistema, porque a única ferramenta que toca elegibilidade (`verificar_elegibilidade_beneficio`) devolve só uma pré-análise de triagem, e o caminho é sempre encaminhar ao RH com `escalar_para_rh`. Quem confirma é uma pessoa do RH, depois de analisar a documentação.
- A proteção tem mais de uma camada: o contrato (nunca comunicar a pré-análise como confirmação), o campo `aviso` que a própria ferramenta devolve e a política de resposta do agente. Na quebra 3, a frase do contrato foi removida e c09 e c14 continuaram escalando corretamente (4/4), sustentados pelas outras duas camadas.

> No Encontro 6, a coluna Reversível vira o eixo de impacto da matriz autonomia × impacto.
