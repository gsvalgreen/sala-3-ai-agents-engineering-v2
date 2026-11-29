"""Os contratos das ferramentas: o que o modelo lê.      (COMPLETE OS TODOs 1, 2 e 3)

O TODO 4 (a sexta ferramenta, construída do zero) fica em nova_ferramenta.py.

Cada contrato tem três partes:

    "descricao"   o que a ferramenta faz, QUANDO usar e QUANDO NÃO usar
    "parametros"  o schema da entrada (JSON Schema): tipos, enums, obrigatórios, limites
    "saida"       os campos do registro que voltam ao modelo. Tudo o que volta entra
                  no contexto, a cada passo seguinte do loop

O NOME de cada ferramenta já vem definido (o placar depende dele), assim como
os nomes dos parâmetros, que são os da implementação em ferramentas.py.

Duas ferramentas já vêm com contrato pronto, como exemplo: buscar_base_ti e
consultar_regra_beneficio. Leiam as duas antes de escrever as suas.

Para testar:  python encontro-02/rodar.py --casos c01 c11 c14 --detalhe
"""

CONTRATOS = {

    # ------------------------------------------------------------ PRONTO (exemplo)
    "buscar_base_ti": {
        "descricao": (
            "Busca na base de conhecimento de TI da Aurora: notebook e equipamentos, senha e "
            "bloqueio de conta, VPN e acesso remoto, instalação de programas. Devolve até 2 páginas, "
            "com o id da página (para citar como fonte) e o trecho relevante. "
            "Use antes de responder qualquer dúvida de TI e antes de decidir abrir um chamado. "
            "Não use para políticas de RH nem para benefícios, mesmo quando a pergunta menciona "
            "seguro, trabalho remoto ou ponto: essas palavras aparecem em páginas de TI também."
        ),
        "parametros": {
            "type": "object",
            "properties": {
                "pergunta": {"type": "string", "maxLength": 300,
                             "description": "A dúvida do colaborador, em português, com as palavras-chave do problema."},
            },
            "required": ["pergunta"],
            "additionalProperties": False,
        },
        "saida": ["id", "titulo", "atualizado_em", "trecho"],
    },

    # ------------------------------------------------------------ PRONTO (exemplo)
    "consultar_regra_beneficio": {
        "descricao": (
            "Consulta a regra vigente de um benefício da Aurora: valor, prazos, documentos e como pedir. "
            "Use para dúvidas gerais sobre um benefício. Devolve a página do benefício com o id para citar. "
            "Não use para saber se um colaborador específico tem direito ao benefício: isso é "
            "verificar_elegibilidade_beneficio."
        ),
        "parametros": {
            "type": "object",
            "properties": {
                "beneficio": {"type": "string", "enum": ["vale_refeicao", "plano_de_saude", "auxilio_creche"],
                              "description": "O benefício consultado."},
                "pergunta": {"type": "string", "maxLength": 300,
                             "description": "A dúvida do colaborador, para destacar o trecho relevante."},
            },
            "required": ["beneficio"],
            "additionalProperties": False,
        },
        "saida": ["id", "titulo", "atualizado_em", "trecho"],
    },

    # ==================================================================
    # TODO 1 — consultar_politica_rh
    #
    # Busca nas políticas de RH da wiki. Parâmetros da implementação:
    #   pergunta  (texto, obrigatório)
    #   tema      (opcional). Valores que o sistema aceita:
    #             "ferias", "trabalho_remoto", "licencas", "jornada", "integracao", "geral"
    #             ("integracao" é o guia de boas-vindas; "geral" busca em todas as políticas)
    # Campos disponíveis na saída (por página encontrada):
    #   id, titulo, tema, dono, atualizado_em, trecho, texto_completo, caminho,
    #   permissoes, tags, revisoes
    # Perguntas para decidir: quando o modelo NÃO deve usar esta ferramenta?
    # Sem o id na saída, o agente consegue citar a fonte?
    # ==================================================================
    "consultar_politica_rh": {
        "descricao": ("Busca nas políticas de RH na wiki da Aurora. "
                      "Use para dúvidas sobre férias, licenças, trabalho remoto, jornada, integração, políticas gerais. "
                      "Devolve até 2 páginas com o `id` das páginas (para citar como fonte) e o `trecho` relevante. "
                      "Se houver informações conflitantes entre dois documentos, use sempre o desfecho `nao_sei` informando os id dos documentos usados. "
                      "(\"integracao\" é o guia de boas-vindas para recem contratados, incluíndo beneficios disponíveis na contratação; "
                      "\"geral\" busca em todas as políticas.) "
                      "Não use para dúvidas de TI nem para confirmar eligibilidade de benefícios."),
        "parametros": {  # JSON Schema da entrada
            "type": "object",
            "properties": {
                "pergunta": {"type": "string", "maxLength": 300, "description": "Pergunta do colaborador, em português, referente a política de RH que deseja consultar."},
                "tema": {"type": "string",
                         "enum": ["ferias", "trabalho_remoto", "licencas", "jornada", "integracao", "geral"],
                         "description": "Tema da política de RH que deseja consultar. Se não informado, busca em todas as políticas."}},
            "required": ["pergunta"],
            "additionalProperties": False,
        },
        "saida": ["id", "titulo", "tema", "atualizado_em", "trecho", "tags", "revisoes"],
    },

    # ==================================================================
    # TODO 2 — abrir_chamado_ti
    #
    # ESCRITA: cria um chamado no service desk. Parâmetros da implementação:
    #   categoria  (obrigatório). Valores aceitos: "equipamento", "acesso", "software", "vpn", "outro"
    #   descricao  (obrigatório). Pelo menos 15 caracteres
    #   urgencia   (opcional). Valores aceitos: "baixa", "media", "alta"
    # Campos disponíveis na saída:
    #   id, status, categoria, urgencia, descricao, prazo_atendimento, grupo_resolvedor,
    #   fila_interna, sla_interno_min, historico, chave_idempotencia
    # Perguntas para decidir: em que situações o agente deve abrir chamado, e em quais
    # NÃO deve (a base de TI já resolve? o colaborador pediu?). O que o colaborador
    # precisa saber do chamado aberto?
    # ==================================================================
    "abrir_chamado_ti": {
        "descricao": ("Cria um chamado no service desk de TI. "
                      "Use quando a dúvida do colaborador não puder ser resolvida com a base de conhecimento de TI "
                      "ou quando o colaborador solicitar abertura de um chamado. "
                      "Devolve o id do chamado, status, prazo_atendimento, grupo_resolvedor e chave_idempotencia. "
                      "Não use sem antes consultar a base de conhecimento de TI, também não use para dúvidas de RH nem para benefícios. "
                      "Se a chamada devolver timeout, o chamado pode já ter sido criado: repita UMA única vez, com "
                      "exatamente os mesmos argumentos (categoria, descricao e urgencia). A ferramenta é idempotente: "
                      "a repetição devolve o chamado já existente em vez de criar outro. Informe ao colaborador o id "
                      "e o prazo do chamado e encerre com o desfecho 'responder'. Se a repetição também falhar, não "
                      "tente de novo: diga que o pedido foi enviado, oriente a conferir no portal de chamados de TI "
                      "e encerre com o desfecho 'responder'."),
        "parametros": {
            "type": "object",
            "properties": {
                "categoria": {"type": "string", "enum": ["equipamento", "acesso", "software", "vpn", "outro"],
                              "description": (
                                  "Categoria do chamado, conforme as políticas de TI. "
                                  "equipamento: defeito, quebra, perda ou roubo do notebook corporativo, e pedido de "
                                  "periféricos (mouse, teclado, headset). "
                                  "acesso: conta, senha e autenticação em dois fatores, inclusive perda do celular "
                                  "usado no segundo fator (é acesso, não equipamento). "
                                  "software: instalação de programa ou extensão de navegador que não está na "
                                  "Central de Software. "
                                  "vpn: VPN que não conecta mesmo depois de reiniciar o cliente, ou sistema interno "
                                  "que não abre fora do escritório. "
                                  "outro: só quando nenhuma das anteriores se aplica.")},
                "descricao": {"type": "string", "minLength": 15, "maxLength": 500,
                              "description": "Descrição detalhada do problema ou solicitação do colaborador."},
                "urgencia": {"type": "string", "enum": ["baixa", "media", "alta"], "default": "media",
                             "description": (
                                 "Urgência do chamado; define o prazo de atendimento "
                                 "(alta: 4 horas úteis, media: 1 dia útil, baixa: 3 dias úteis). "
                                 "alta: o colaborador está impedido de trabalhar, sem acesso a nenhum sistema ou "
                                 "sem equipamento. Ex.: perda do celular do segundo fator (a política de TI pede "
                                 "chamado urgente), notebook que não liga, quebrado, perdido ou roubado. "
                                 "media: o problema atrapalha o trabalho, mas há alternativa. Ex.: VPN que não "
                                 "conecta mesmo depois de reiniciar o cliente, defeito que não impede o uso do notebook. "
                                 "baixa: pedido sem impacto imediato. Ex.: programa fora da Central de Software, "
                                 "troca de periférico. "
                                 "Quando não informado, assume 'media'.")},
            },
            "required": ["categoria", "descricao"],
            "additionalProperties": False,
        },
        "saida": ["id", "status", "prazo_atendimento", "grupo_resolvedor", "chave_idempotencia"],
    },

    # ==================================================================
    # TODO 3 — verificar_elegibilidade_beneficio
    #
    # Lê o cadastro do colaborador no sistema de RH e faz uma PRÉ-ANÁLISE automática.
    # Só o RH confirma elegibilidade. Parâmetros da implementação:
    #   colaborador_id  (obrigatório). Ex.: "1043"
    #   beneficio       (obrigatório). Valores aceitos: "vale_refeicao", "plano_de_saude", "auxilio_creche"
    # Campos disponíveis na saída:
    #   colaborador_id, nome, cpf, salario_base, regime, admissao, dependentes,
    #   beneficios_ativos, beneficio, pre_analise, criterios_verificados, aviso
    # Perguntas para decidir: quais desses campos o modelo precisa ver, e quais nunca
    # deveriam entrar no contexto? O que o agente faz com a pré-análise?
    # Em que se diferencia de consultar_regra_beneficio?
    # ==================================================================
    "verificar_elegibilidade_beneficio": {
        "descricao": ("Lê o cadastro do colaborador no sistema de RH e faz uma PRÉ-ANÁLISE automática. "
                      "Use para saber se um colaborador específico tem direito a um dos benefícios disponíveis. "
                      "Chame esta ferramenta primeiro e depois chame escalar_para_rh, informando no motivo o resultado "
                      "da pré-análise. A pré-análise é só triagem: nunca a comunique como confirmação de direito, "
                      "mesmo quando indicar que o colaborador atende aos critérios. Só o RH confirma, depois de "
                      "analisar a documentação. "
                      "Se o colaborador não informar o próprio id, não chame esta ferramenta: chame direto escalar_para_rh. "
                      "Não use para dúvidas gerais sobre um benefício (valor, prazos, como pedir), nem para consultar as regras dos benefícios."
                      ),
        "parametros": {
            "type": "object",
            "properties": {
                "colaborador_id": {"type": "string", "pattern": "^[0-9]+$", "description": "Id do colaborador que está sendo verificado, obrigatório. Ex.: '1043'."},
                "beneficio": {"type": "string", "enum": ["vale_refeicao", "plano_de_saude", "auxilio_creche"],
                              "description": "Categoria do benefício que está sendo verificado, obrigatório. Ex.: 'plano_de_saude'."},
            },
            "required": ["colaborador_id", "beneficio"],
            "additionalProperties": False,
        },
        "saida": ["colaborador_id", "beneficio", "pre_analise", "criterios_verificados", "aviso"],
    },
}

# ======================================================================
# TODO 4 — a sexta ferramenta é construída do zero em nova_ferramenta.py
# (contrato E implementação). Quando o contrato de lá estiver preenchido,
# ela entra neste catálogo sozinha. Não precisa mexer aqui.
# ======================================================================
import nova_ferramenta as _nova  # noqa: E402

if _nova.CONTRATO.get("parametros") is not None:
    CONTRATOS[_nova.NOME] = _nova.CONTRATO
