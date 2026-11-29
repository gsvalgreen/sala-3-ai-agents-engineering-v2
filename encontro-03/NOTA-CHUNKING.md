# Nota de chunking · Equipe: ____________

Caso: (x) Aurora  ( ) domínio próprio: ____________

## 1. O que adotamos

Estratégia de chunking: por estrutura (um chunk por seção `##`), com o prefixo "Título > Seção" no texto do chunk.
Busca (vetor, BM25 ou híbrida): vetor (`intfloat/multilingual-e5-small`).
Tratamento de versões e de autoridade: só a versão vigente de cada `politica` (`so_vigente`) e só páginas com `autoridade: oficial` (`so_oficial`).
k (quantos trechos o agente recebe): 5.

## 2. Por quê

Tabela do passo 4 (formato: achou/casos (contaminados); k=3 quando não indicado; em negrito, a adotada):

| configuração | normal | excecao | conflito | termo-exato | autoridade | total |
|---|---|---|---|---|---|---|
| base: tamanho 400 · vetor | 7/7 (0) | 2/2 (1) | 2/3 (3) | 3/3 (1) | 1/1 (0) | 15/16 (5) |
| tamanho 800/100 · vetor | 7/7 (0) | 2/2 (0) | 3/3 (2) | 3/3 (0) | 1/1 (0) | 16/16 (2) |
| estrutura · vetor | 6/7 (0) | 2/2 (0) | 2/3 (3) | 3/3 (0) | 1/1 (0) | 14/16 (3) |
| estrutura sem prefixo · vetor | 5/7 (0) | 2/2 (0) | 2/3 (3) | 2/3 (1) | 1/1 (0) | 12/16 (4) |
| estrutura · bm25 | 5/7 (0) | 2/2 (0) | 1/3 (3) | 3/3 (0) | 1/1 (0) | 12/16 (3) |
| estrutura · híbrida | 6/7 (0) | 2/2 (0) | 1/3 (3) | 3/3 (0) | 1/1 (0) | 13/16 (3) |
| estrutura · vetor · só vigente | 6/7 (0) | 2/2 (0) | 3/3 (0) | 3/3 (0) | 1/1 (0) | 15/16 (0) |
| estrutura · híbrida · só vigente | 6/7 (0) | 2/2 (0) | 3/3 (0) | 3/3 (0) | 1/1 (0) | 15/16 (0) |
| estrutura · vetor · só vigente · só oficial | 6/7 (0) | 2/2 (0) | 3/3 (0) | 3/3 (0) | 1/1 (0) | 15/16 (0) |
| estrutura · vetor · só vigente · só oficial · k=1 | 6/7 (0) | 2/2 (0) | 2/3 (1) | 3/3 (0) | 1/1 (0) | 14/16 (1) |
| **estrutura · vetor · só vigente · só oficial · k=5** | 7/7 (0) | 2/2 (0) | 3/3 (0) | 3/3 (0) | 1/1 (0) | **16/16 (0)** |
| tamanho 800/100 · vetor · só vigente · só oficial | 7/7 (0) | 2/2 (0) | 3/3 (0) | 3/3 (0) | 1/1 (0) | 16/16 (0) |

- **A base acha quase tudo (15/16), mas contamina 5 casos.** Os três de conflito trazem a Política de Home Office de 2024 (`confluence-rh`) antes ou no lugar da atual: "até 2 dias", "R$ 80,00", "outro país não é permitido". Para o agente, isso é pior do que não achar, porque ele responde errado e ainda cita uma fonte.
- **Mudar só o chunking não resolve conflito.** Estrutura, BM25 e híbrida ficam todas com 3 contaminados no conflito. A mudança que zera a contaminação é `so_vigente`: estrutura · vetor passa de 14/16 (3) para 15/16 (0).
- **O prefixo "Título > Seção" é necessário.** Sem ele, a estrutura cai de 14/16 para 12/16. Um chunk "1.1 Cada colaborador pode..." não diz de que política é.
- **Vetor e não híbrida.** Depois do filtro de vigência, as duas empatam (15/16 (0)). Antes do filtro, a híbrida foi pior no conflito (1/3 contra 2/3). Nesta base, os termos exatos (erro 809, AUR-S2) já estão no título da seção e o vetor acerta 3/3 com eles. Não pagamos um segundo índice que o placar não mostrou valer.
- **`so_oficial` não mudou nenhum número.** O A1 já passava: a página oficial do vale-refeição (R$ 45,00) aparece antes do guia de integração (`autoridade: resumo`, R$ 42,00). Mantemos o filtro porque custa só uma condição e é o único que impede o resumo de competir quando a pergunta vier formulada como no guia.
- **k=5 e não 3.** Com k=3 falta o N5. Com k=5 o placar chega a 16/16 sem nenhum contaminado. Já k=1 perde dois casos (14/16 (1)).
- **Estrutura com k=5, e não 800/100 com k=3, que também fez 16/16 (0).** A estrutura entrega em média 1.116 caracteres por pergunta, contra 1.753 do 800/100, ou seja, 36% menos contexto. E 81 dos 90 chunks carregam a seção, o que permite citar a cláusula (ex.: "Equipamentos corporativos > 1."); os 33 chunks de 800 não têm seção nenhuma.
- **Critério de reversão:** se aparecer um caso de termo exato que o vetor erra (por exemplo, um código de erro que não está no título da seção), ligamos a híbrida, que empatou aqui.

## 3. O que ela não resolve

**Caso S3: "A empresa paga parte da minha pós-graduação?" Causa: sem resposta.** A wiki não tem política de auxílio-educação. Mesmo assim, a configuração adotada devolve 5 trechos com cara de resposta: bem-estar ("plano básico pago pela Aurora"), licenças e "4.1 A empresa paga um auxílio home office...". O "empresa paga" da pergunta aproxima a busca de qualquer benefício pago.

Também não dá para decidir pelo score. A nota do 1º trecho nos casos sem resposta (S1 0,867; S2 0,829; S3 0,837) fica dentro da faixa dos casos com resposta (de 0,858 no C3 a 0,930 no A1). Um corte em 0,87 descartaria os três, mas também o C3, que tem resposta.

Nenhuma configuração de busca resolve isso. O "não sei" tem que ser decidido no agente: ele só responde se um trecho contiver a resposta à pergunta feita, e cita esse trecho, como na política de resposta do Encontro 1. Sem esse trecho, o desfecho é "não sei" com encaminhamento para Benefícios, e não uma resposta montada a partir do trecho mais parecido. O placar de busca não mede isso (S1 a S3 ficam fora do total). Quem mede é o eval do agente.

Também ficou frágil o **N5** ("Roubaram meu notebook..."), por causa do chunking. Com k=3 ele falha: a cláusula "1. Defeito, quebra, perda ou roubo" fica em 4º lugar, atrás do seguro, da abertura da página e da devolução de equipamentos do desligamento. Todos falam de "notebook". O k=5 resolve, mas por pouco.

## 4. O que a ingestão precisa garantir

| metadado | quem preenche | quando é atualizado | se estiver errado |
|---|---|---|---|
| `politica` | o `dono` da página (Pessoas & Cultura, Benefícios, Financeiro, TI) | ao criar a página; uma nova versão reutiliza o mesmo valor da anterior | se a página de 2024 tiver um `politica` diferente de `trabalho-remoto`, o `so_vigente` não a descarta e o agente volta a responder "até 2 dias" e "R$ 80,00", citando a fonte (C1 a C3) |
| `vigencia` | o `dono`, com a data de entrada em vigor (não o `atualizado_em`) | a cada nova versão publicada | uma data trocada faz o filtro manter a versão velha e jogar fora a nova: o agente erra com confiança, o pior caso possível |
| `autoridade` | quem administra o espaço da wiki (governança), e não o autor | quando a página é publicada ou rebaixada | um resumo marcado como `oficial` (o guia de integração, do Time de Onboarding) volta a competir com a política: o agente pode responder R$ 42,00 em vez de R$ 45,00 (A1) |
| títulos `#` e `##` | o autor da página | a cada edição | uma página sem seções vira um chunk misturado; um título vago tira do prefixo o que diz de que política é o trecho (sem prefixo, 12/16) |
| `espaco` | o `dono`, ao publicar | ao mover a página de espaço | no Encontro 4 ele vira controle de acesso: um espaço errado esconde a página do especialista certo ou a mostra a quem não devia ver |

A ingestão deve **recusar** uma página sem `politica`, `vigencia` ou `autoridade`, em vez de aceitar um valor neutro em silêncio. Deve também avisar quando duas páginas têm o mesmo `politica` e a mesma `vigencia`, porque aí o filtro não tem como escolher entre elas.
