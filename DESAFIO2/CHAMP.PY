
ChampPy - Sistema de Gerenciamento de Campeonatos Esportivos
Desafio 2 - Lógica de Programação - Etapas 1 e 2
Formato: pontos corridos (vitória = 3, empate = 1, derrota = 0)

Requer Python 3.10+ (uso de match ... case).

Estruturas em memória:
  equipes  -> lista de dicionários {codigo, nome, cidade, treinador, stats}
  partidas -> lista de dicionários {mandante, visitante, gols_m, gols_v}
"""

# ----------------------------------------------------------------------
# DADOS GLOBAIS (apenas em memória)
# ----------------------------------------------------------------------
equipes = []
partidas = []

PONTOS_VITORIA = 3
PONTOS_EMPATE = 1
PONTOS_DERROTA = 0
LARGURA = 60


# ----------------------------------------------------------------------
# FUNÇÕES AUXILIARES (entrada de dados e formatação)
# ----------------------------------------------------------------------
def linha(char="="):
    """Imprime uma linha separadora."""
    print(char * LARGURA)


def ler_inteiro(mensagem, minimo=None):
    """
    Lê um número inteiro do teclado, repetindo até ser válido.
    Parâmetros: mensagem (str) - texto exibido; minimo (int|None) - valor mínimo aceito.
    Retorno: int válido.
    """
    while True:
        valor = input(mensagem).strip()
        try:
            numero = int(valor)
        except ValueError:
            print("  [ERRO] Digite um número inteiro válido.")
            continue
        if minimo is not None and numero < minimo:
            print(f"  [ERRO] O valor deve ser maior ou igual a {minimo}.")
            continue
        return numero


def ler_texto_obrigatorio(mensagem):
    """Lê um texto que não pode ser vazio. Retorna o texto sem espaços nas pontas."""
    while True:
        texto = input(mensagem).strip()
        if texto != "":
            return texto
        print("  [ERRO] Este campo é obrigatório e não pode ficar vazio.")


def confirmar(mensagem):
    """Pergunta S/N ao usuário. Retorna True se a resposta for 'S'."""
    while True:
        resp = input(mensagem + " (S/N): ").strip().upper()
        if resp in ("S", "N"):
            return resp == "S"
        print("  [ERRO] Responda apenas com S ou N.")


def formatar_saldo(valor):
    """Formata o saldo de gols com sinal (+4, -2, 0)."""
    if valor > 0:
        return f"+{valor}"
    return str(valor)


def nome_ja_existe(nome, ignorar_codigo=None):
    """
    Verifica se já existe equipe com o nome informado (sem diferenciar maiúsculas/minúsculas).
    Parâmetros: nome (str); ignorar_codigo (int|None) - equipe a desconsiderar (usado na alteração).
    Retorno: bool.
    """
    for eq in equipes:
        if eq["codigo"] != ignorar_codigo and eq["nome"].lower() == nome.lower():
            return True
    return False


def equipe_tem_partidas(codigo):
    """Retorna True se a equipe participou de alguma partida registrada."""
    for p in partidas:
        if p["mandante"] == codigo or p["visitante"] == codigo:
            return True
    return False


def nome_da_equipe(codigo):
    """Retorna o nome da equipe pelo código (ou '?' se não existir mais)."""
    eq = buscar_equipe(codigo)
    return eq["nome"] if eq is not None else "?"


# ----------------------------------------------------------------------
# ETAPA 1 - MENU, CADASTRO, LISTAGEM, BUSCA
# ----------------------------------------------------------------------
def exibir_menu():
    """Apresenta o menu principal (versão completa da Etapa 2)."""
    print()
    linha()
    print("CHAMPPY | MENU PRINCIPAL")
    linha()
    print(" 1 - Cadastrar equipe")
    print(" 2 - Listar equipes")
    print(" 3 - Registrar partida")
    print(" 4 - Consultar equipe")
    print(" 5 - Consultar resultados")
    print(" 6 - Exibir classificação")
    print(" 7 - Consultar resumo do campeonato")
    print(" 8 - Alterar cadastro de equipe")
    print(" 9 - Excluir equipe")
    print("10 - Visualizar matriz de confrontos")
    print("11 - Consultar análise estatística")
    print("12 - Consultar ranking de aproveitamento")
    print("13 - Realizar busca recursiva")
    print("14 - Calcular total de gols por recursão")
    print("15 - Gerar relatório consolidado")
    print(" 0 - Encerrar aplicação")
    linha("-")


def criar_estatisticas():
    """Cria a estrutura de indicadores de desempenho, inicialmente zerada."""
    return {"PJ": 0, "V": 0, "E": 0, "D": 0, "GP": 0, "GC": 0, "SG": 0, "PTS": 0}


def buscar_equipe(codigo):
    """
    Localiza uma equipe pelo código (busca convencional, com laço for).
    Parâmetro: codigo (int). Retorno: dicionário da equipe ou None.
    """
    for eq in equipes:
        if eq["codigo"] == codigo:
            return eq
    return None


def cadastrar_equipe():
    """Cadastra uma nova equipe validando código, nome, cidade e treinador."""
    print("\n--- CADASTRAR EQUIPE ---")
    codigo = ler_inteiro("Código da equipe: ", minimo=1)
    if buscar_equipe(codigo) is not None:
        print("  [ERRO] Já existe uma equipe com esse código. Cadastro cancelado.")
        return

    nome = ler_texto_obrigatorio("Nome da equipe: ")
    if nome_ja_existe(nome):
        print("  [ERRO] Já existe uma equipe com esse nome. Cadastro cancelado.")
        return

    cidade = ler_texto_obrigatorio("Cidade de origem: ")
    treinador = ler_texto_obrigatorio("Nome do treinador: ")

    equipes.append({
        "codigo": codigo,
        "nome": nome,
        "cidade": cidade,
        "treinador": treinador,
        "stats": criar_estatisticas(),
    })
    print(f"  Equipe '{nome}' cadastrada com sucesso!")


def listar_equipes():
    """Exibe as equipes na ordem de cadastro."""
    print("\n--- EQUIPES CADASTRADAS ---")
    if len(equipes) == 0:
        print("Nenhuma equipe cadastrada até o momento.")
        return
    print(f"{'Cód.':<6}{'Equipe':<25}{'Cidade':<20}{'Treinador':<20}")
    linha("-")
    for eq in equipes:
        print(f"{eq['codigo']:<6}{eq['nome']:<25}{eq['cidade']:<20}{eq['treinador']:<20}")


# ----------------------------------------------------------------------
# ETAPA 1 - PARTIDAS E ESTATÍSTICAS
# ----------------------------------------------------------------------
def confronto_ja_registrado(cod_mandante, cod_visitante):
    """Verifica se já existe partida com a mesma combinação mandante x visitante."""
    for p in partidas:
        if p["mandante"] == cod_mandante and p["visitante"] == cod_visitante:
            return True
    return False


def atualizar_estatisticas(mandante, visitante, gols_m, gols_v):
    """
    Atualiza os indicadores das duas equipes após uma partida.
    Parâmetros: mandante/visitante (dict das equipes); gols_m/gols_v (int).
    """
    sm = mandante["stats"]
    sv = visitante["stats"]

    # Atualizações comuns às duas equipes
    sm["PJ"] += 1
    sv["PJ"] += 1
    sm["GP"] += gols_m
    sm["GC"] += gols_v
    sv["GP"] += gols_v
    sv["GC"] += gols_m

    if gols_m > gols_v:                      # mandante venceu
        sm["V"] += 1
        sm["PTS"] += PONTOS_VITORIA
        sv["D"] += 1
        sv["PTS"] += PONTOS_DERROTA
    elif gols_m < gols_v:                    # visitante venceu
        sv["V"] += 1
        sv["PTS"] += PONTOS_VITORIA
        sm["D"] += 1
        sm["PTS"] += PONTOS_DERROTA
    else:                                    # empate
        sm["E"] += 1
        sv["E"] += 1
        sm["PTS"] += PONTOS_EMPATE
        sv["PTS"] += PONTOS_EMPATE

    # Saldo de gols: SG = GP - GC
    sm["SG"] = sm["GP"] - sm["GC"]
    sv["SG"] = sv["GP"] - sv["GC"]


def registrar_partida():
    """Registra uma partida, validando as regras de negócio."""
    print("\n--- REGISTRAR PARTIDA ---")
    if len(equipes) < 2:
        print("  [ERRO] É necessário ter ao menos 2 equipes cadastradas.")
        return

    cod_m = ler_inteiro("Código da equipe mandante: ")
    mandante = buscar_equipe(cod_m)
    if mandante is None:
        print("  [ERRO] Equipe mandante não encontrada.")
        return

    cod_v = ler_inteiro("Código da equipe visitante: ")
    visitante = buscar_equipe(cod_v)
    if visitante is None:
        print("  [ERRO] Equipe visitante não encontrada.")
        return

    if cod_m == cod_v:
        print("  [ERRO] Uma equipe não pode enfrentar a si mesma.")
        return

    if confronto_ja_registrado(cod_m, cod_v):
        print("  [ERRO] Este confronto (com esse mando de campo) já foi registrado.")
        return

    # Laço de validação: gols devem ser inteiros >= 0
    gols_m = ler_inteiro(f"Gols de {mandante['nome']} (mandante): ", minimo=0)
    gols_v = ler_inteiro(f"Gols de {visitante['nome']} (visitante): ", minimo=0)

    print(f"\n  {mandante['nome']} {gols_m} x {gols_v} {visitante['nome']}")
    if not confirmar("  Confirmar resultado?"):
        print("  Registro cancelado.")
        return

    partidas.append({"mandante": cod_m, "visitante": cod_v,
                     "gols_m": gols_m, "gols_v": gols_v})
    atualizar_estatisticas(mandante, visitante, gols_m, gols_v)
    print("  Partida registrada e estatísticas atualizadas!")


def consultar_equipe():
    """Exibe os dados cadastrais e o desempenho de uma equipe."""
    print("\n--- CONSULTAR EQUIPE ---")
    codigo = ler_inteiro("Código da equipe: ")
    eq = buscar_equipe(codigo)
    if eq is None:
        print("  [ERRO] Equipe não encontrada para o código informado.")
        return
    s = eq["stats"]
    linha()
    print("DESEMPENHO DA EQUIPE")
    linha()
    print(f"Código: {eq['codigo']}")
    print(f"Equipe: {eq['nome']}")
    print(f"Cidade: {eq['cidade']}")
    print(f"Treinador: {eq['treinador']}")
    print()
    print(f"Partidas jogadas: {s['PJ']}")
    print(f"Vitórias: {s['V']}")
    print(f"Empates: {s['E']}")
    print(f"Derrotas: {s['D']}")
    print()
    print(f"Gols marcados: {s['GP']}")
    print(f"Gols sofridos: {s['GC']}")
    print(f"Saldo de gols: {formatar_saldo(s['SG'])}")
    print()
    print(f"Pontos conquistados: {s['PTS']}")
    linha()


def listar_resultados():
    """Exibe todas as partidas registradas."""
    print("\n--- RESULTADOS REGISTRADOS ---")
    if len(partidas) == 0:
        print("Nenhuma partida foi registrada até o momento.")
        return
    for p in partidas:
        print(f"{nome_da_equipe(p['mandante'])} {p['gols_m']} x {p['gols_v']} "
              f"{nome_da_equipe(p['visitante'])}")


def chave_classificacao(eq):
    """Chave de ordenação: pontos, vitórias, saldo, gols pró (desc) e nome (asc)."""
    s = eq["stats"]
    return (-s["PTS"], -s["V"], -s["SG"], -s["GP"], eq["nome"].lower())


def gerar_classificacao():
    """
    Gera a classificação dinamicamente (sem alterar a lista original de equipes).
    Retorno: nova lista de equipes ordenada.
    """
    return sorted(equipes, key=chave_classificacao)


def exibir_classificacao():
    """Imprime a tabela de classificação."""
    print("\n--- TABELA DE CLASSIFICAÇÃO ---")
    if len(equipes) == 0:
        print("Nenhuma equipe cadastrada.")
        return
    tabela = gerar_classificacao()
    print(f"{'Pos.':<6}{'Equipe':<25}{'PJ':>3}{'V':>4}{'E':>4}{'D':>4}"
          f"{'GP':>5}{'GC':>5}{'SG':>5}{'PTS':>5}")
    linha("-")
    posicao = 1
    for eq in tabela:
        s = eq["stats"]
        print(f"{str(posicao) + 'º':<6}{eq['nome']:<25}{s['PJ']:>3}{s['V']:>4}{s['E']:>4}"
              f"{s['D']:>4}{s['GP']:>5}{s['GC']:>5}{formatar_saldo(s['SG']):>5}{s['PTS']:>5}")
        posicao += 1


def calcular_totais():
    """
    Percorre as partidas e calcula totais gerais.
    Retorno: dict com total_gols, empates, vitorias_mandante, vitorias_visitante.
    """
    total_gols = 0
    empates = 0
    v_mand = 0
    v_vis = 0
    for p in partidas:
        total_gols += p["gols_m"] + p["gols_v"]
        if p["gols_m"] == p["gols_v"]:
            empates += 1
        elif p["gols_m"] > p["gols_v"]:
            v_mand += 1
        else:
            v_vis += 1
    return {"total_gols": total_gols, "empates": empates,
            "v_mand": v_mand, "v_vis": v_vis}


def resumo_campeonato():
    """Apresenta o resumo geral do campeonato (Requisito 09)."""
    print("\n--- RESUMO DO CAMPEONATO ---")
    t = calcular_totais()
    qtd = len(partidas)
    print(f"Total de equipes cadastradas: {len(equipes)}")
    print(f"Total de partidas realizadas: {qtd}")
    print(f"Total de gols marcados: {t['total_gols']}")
    if qtd == 0:
        print("Ainda não existem dados suficientes para calcular a média de gols "
              "e as demais estatísticas de partidas.")
        return
    print(f"Média de gols por partida: {t['total_gols'] / qtd:.2f}")
    print(f"Partidas terminadas em empate: {t['empates']}")
    print(f"Partidas com vencedor: {qtd - t['empates']}")


# ----------------------------------------------------------------------
# ETAPA 2 - ALTERAR E EXCLUIR EQUIPES
# ----------------------------------------------------------------------
def alterar_equipe():
    """Altera nome, cidade e/ou treinador (o código e as estatísticas são protegidos)."""
    print("\n--- ALTERAR CADASTRO DE EQUIPE ---")
    codigo = ler_inteiro("Código da equipe: ")
    eq = buscar_equipe(codigo)
    if eq is None:
        print("  [ERRO] Equipe não encontrada.")
        return

    while True:
        print(f"\nEquipe: {eq['codigo']} - {eq['nome']} | {eq['cidade']} | {eq['treinador']}")
        print("1 - Alterar nome")
        print("2 - Alterar cidade")
        print("3 - Alterar treinador")
        print("0 - Concluir alterações")
        opcao = input("O que deseja modificar? ").strip()

        match opcao:
            case "1":
                novo = ler_texto_obrigatorio("Novo nome: ")
                if nome_ja_existe(novo, ignorar_codigo=eq["codigo"]):
                    print("  [ERRO] Já existe outra equipe com esse nome.")
                else:
                    eq["nome"] = novo
                    print("  Nome alterado.")
            case "2":
                eq["cidade"] = ler_texto_obrigatorio("Nova cidade: ")
                print("  Cidade alterada.")
            case "3":
                eq["treinador"] = ler_texto_obrigatorio("Novo treinador: ")
                print("  Treinador alterado.")
            case "0":
                print("  Alterações concluídas.")
                return
            case _:
                print("  [ERRO] Opção inválida.")


def excluir_equipe():
    """Exclui uma equipe (somente se não tiver partidas e com confirmação)."""
    print("\n--- EXCLUIR EQUIPE ---")
    codigo = ler_inteiro("Código da equipe: ")
    eq = buscar_equipe(codigo)
    if eq is None:
        print("  [ERRO] Equipe não encontrada.")
        return
    if equipe_tem_partidas(codigo):
        print("  [ERRO] Esta equipe já participou de partidas e não pode ser excluída.")
        return
    if confirmar(f"  Confirma a exclusão da equipe '{eq['nome']}'?"):
        equipes.remove(eq)
        print("  Equipe excluída com sucesso.")
    else:
        print("  Exclusão cancelada.")


# ----------------------------------------------------------------------
# ETAPA 2 - MATRIZES DE CONFRONTOS
# ----------------------------------------------------------------------
def construir_matrizes():
    """
    Constrói as matrizes de confrontos com listas aninhadas.
    Linhas = mandante; colunas = visitante (mesma ordem da lista 'equipes').
      matriz_gp -> gols marcados pelo mandante
      matriz_gc -> gols sofridos pelo mandante
    Posições sem resultado (inclusive a diagonal) valem -1.
    Retorno: (matriz_gp, matriz_gc).
    """
    n = len(equipes)
    matriz_gp = []
    matriz_gc = []
    for i in range(n):
        matriz_gp.append([-1] * n)
        matriz_gc.append([-1] * n)

    # Mapeia código -> índice na lista (para manter a correspondência linha/coluna)
    indice = {}
    for i in range(n):
        indice[equipes[i]["codigo"]] = i

    for p in partidas:
        i = indice[p["mandante"]]
        j = indice[p["visitante"]]
        matriz_gp[i][j] = p["gols_m"]
        matriz_gc[i][j] = p["gols_v"]
    return matriz_gp, matriz_gc


def imprimir_matriz(titulo, matriz):
    """Imprime uma matriz com cabeçalho de códigos das equipes."""
    print(f"\n{titulo}")
    print("(linhas = mandante | colunas = visitante | -1 = sem resultado)")
    cab = f"{'':>8}"
    for eq in equipes:
        cab += f"{eq['codigo']:>7}"
    print(cab)
    linha("-")
    for i in range(len(matriz)):
        texto = f"{equipes[i]['codigo']:>7} |"
        for j in range(len(matriz[i])):
            texto += f"{matriz[i][j]:>6} "
        print(texto)


def visualizar_matriz():
    """Exibe as duas matrizes de confrontos."""
    print("\n--- MATRIZ DE CONFRONTOS ---")
    if len(equipes) < 2:
        print("São necessárias ao menos 2 equipes para montar a matriz.")
        return
    matriz_gp, matriz_gc = construir_matrizes()
    imprimir_matriz("MATRIZ 1 - Gols marcados pelo mandante", matriz_gp)
    imprimir_matriz("MATRIZ 2 - Gols sofridos pelo mandante", matriz_gc)
    print("\nLegenda das equipes:")
    for eq in equipes:
        print(f"  {eq['codigo']} = {eq['nome']}")


# ----------------------------------------------------------------------
# ETAPA 2 - ANÁLISE ESTATÍSTICA E RANKING
# ----------------------------------------------------------------------
def calcular_aproveitamento(eq):
    """
    Aproveitamento percentual: A = PTS / (PJ * 3) * 100 (0% se PJ == 0).
    Parâmetro: eq (dict). Retorno: float.
    """
    pj = eq["stats"]["PJ"]
    if pj == 0:
        return 0.0
    return eq["stats"]["PTS"] / (pj * 3) * 100


def equipes_com_jogos():
    """Retorna a lista de equipes que já disputaram ao menos uma partida."""
    resultado = []
    for eq in equipes:
        if eq["stats"]["PJ"] > 0:
            resultado.append(eq)
    return resultado


def melhor_ataque():
    """Equipe com mais gols marcados (desempate: ordem alfabética). None se sem dados."""
    jogaram = equipes_com_jogos()
    if len(jogaram) == 0:
        return None
    return sorted(jogaram, key=lambda e: (-e["stats"]["GP"], e["nome"].lower()))[0]


def melhor_defesa():
    """Equipe com menor média de gols sofridos por jogo (PJ >= 1). None se sem dados."""
    jogaram = equipes_com_jogos()
    if len(jogaram) == 0:
        return None
    return sorted(jogaram, key=lambda e: (e["stats"]["GC"] / e["stats"]["PJ"],
                                           e["nome"].lower()))[0]


def maior_saldo():
    """Equipe com maior saldo de gols positivo. None se ninguém tem saldo > 0."""
    candidatas = []
    for eq in equipes_com_jogos():
        if eq["stats"]["SG"] > 0:
            candidatas.append(eq)
    if len(candidatas) == 0:
        return None
    return sorted(candidatas, key=lambda e: (-e["stats"]["SG"], e["nome"].lower()))[0]


def maior_aproveitamento():
    """Equipe com maior aproveitamento (entre as que jogaram). None se sem dados."""
    jogaram = equipes_com_jogos()
    if len(jogaram) == 0:
        return None
    return sorted(jogaram, key=lambda e: (-calcular_aproveitamento(e),
                                           e["nome"].lower()))[0]


def partida_maior_goleada():
    """Partida com maior diferença absoluta de gols (1ª registrada em caso de empate)."""
    melhor = None
    for p in partidas:
        if melhor is None or abs(p["gols_m"] - p["gols_v"]) > abs(melhor["gols_m"] - melhor["gols_v"]):
            melhor = p
    return melhor


def partida_mais_gols():
    """Partida com maior quantidade total de gols (1ª registrada em caso de empate)."""
    melhor = None
    for p in partidas:
        if melhor is None or p["gols_m"] + p["gols_v"] > melhor["gols_m"] + melhor["gols_v"]:
            melhor = p
    return melhor


def descrever_partida(p):
    """Texto 'Mandante X x Y Visitante' de uma partida."""
    return (f"{nome_da_equipe(p['mandante'])} {p['gols_m']} x {p['gols_v']} "
            f"{nome_da_equipe(p['visitante'])}")


def analise_estatistica():
    """Relatório estatístico (Requisito 12)."""
    print("\n--- ANÁLISE ESTATÍSTICA DE DESEMPENHO ---")
    qtd = len(partidas)
    if qtd == 0:
        print("Ainda não existem partidas registradas; não há dados suficientes "
              "para as estatísticas.")
        return
    t = calcular_totais()
    print(f"Total de gols: {t['total_gols']}")
    print(f"Média de gols por partida: {t['total_gols'] / qtd:.2f}")
    print(f"Percentual de empates: {t['empates'] / qtd * 100:.1f}%")
    print(f"Maior goleada: {descrever_partida(partida_maior_goleada())}")

    eq = melhor_ataque()
    print(f"Melhor ataque: {eq['nome']} ({eq['stats']['GP']} gols marcados)")
    eq = melhor_defesa()
    media = eq["stats"]["GC"] / eq["stats"]["PJ"]
    print(f"Melhor defesa: {eq['nome']} ({media:.2f} gols sofridos por jogo)")
    eq = maior_saldo()
    if eq is None:
        print("Maior saldo de gols: nenhuma equipe com saldo positivo.")
    else:
        print(f"Maior saldo de gols: {eq['nome']} ({formatar_saldo(eq['stats']['SG'])})")
    eq = maior_aproveitamento()
    print(f"Maior aproveitamento: {eq['nome']} ({calcular_aproveitamento(eq):.1f}%)")


def gerar_ranking_aproveitamento():
    """
    Ranking de aproveitamento (somente equipes com PJ >= 1).
    Critérios: aproveitamento, vitórias, saldo de gols, nome (A-Z).
    Retorno: nova lista ordenada (não altera a original).
    """
    return sorted(equipes_com_jogos(),
                  key=lambda e: (-calcular_aproveitamento(e), -e["stats"]["V"],
                                 -e["stats"]["SG"], e["nome"].lower()))


def ranking_aproveitamento():
    """Imprime o ranking de aproveitamento."""
    print("\n--- RANKING DE APROVEITAMENTO ---")
    ranking = gerar_ranking_aproveitamento()
    if len(ranking) == 0:
        print("Nenhuma equipe disputou partidas ainda.")
        return
    print(f"{'Pos.':<6}{'Cód.':<7}{'Equipe':<25}{'PJ':>4}{'PTS':>5}{'Aprov.':>10}")
    linha("-")
    posicao = 1
    for eq in ranking:
        s = eq["stats"]
        print(f"{str(posicao) + 'º':<6}{eq['codigo']:<7}{eq['nome']:<25}{s['PJ']:>4}"
              f"{s['PTS']:>5}{calcular_aproveitamento(eq):>9.1f}%")
        posicao += 1


# ----------------------------------------------------------------------
# ETAPA 2 - RECURSIVIDADE
# ----------------------------------------------------------------------
def buscar_equipe_recursivo(lista, codigo, indice=0):
    """
    Busca recursiva de equipe pelo código (sem for/while).
    Parâmetros: lista (list de equipes); codigo (int); indice (int) - posição atual.
    Retorno: dict da equipe encontrada ou None.
    """
    if indice >= len(lista):                         # caso-base 1: fim da lista
        return None
    if lista[indice]["codigo"] == codigo:            # caso-base 2: encontrou
        return lista[indice]
    return buscar_equipe_recursivo(lista, codigo, indice + 1)   # chamada recursiva


def somar_gols_recursivo(lista, indice=0):
    """
    Soma recursivamente os elementos de uma lista numérica (sem for/while).
    Parâmetros: lista (list de int) - gols totais de cada partida; indice (int).
    Retorno: int - soma dos elementos a partir de 'indice'.
    """
    if indice >= len(lista):                         # caso-base: lista esgotada
        return 0
    return lista[indice] + somar_gols_recursivo(lista, indice + 1)  # acumula


def realizar_busca_recursiva():
    """Executa a busca recursiva e compara com a busca convencional."""
    print("\n--- BUSCA RECURSIVA DE EQUIPE ---")
    codigo = ler_inteiro("Código da equipe: ")
    rec = buscar_equipe_recursivo(equipes, codigo)
    conv = buscar_equipe(codigo)

    if rec is None:
        print("Busca recursiva: equipe não encontrada (None).")
    else:
        print(f"Busca recursiva: {rec['codigo']} - {rec['nome']} ({rec['cidade']})")
    if conv is None:
        print("Busca convencional: equipe não encontrada (None).")
    else:
        print(f"Busca convencional: {conv['codigo']} - {conv['nome']} ({conv['cidade']})")

    if rec is conv:
        print("Comparação: os dois métodos retornaram o MESMO resultado.")
    else:
        print("Comparação: os métodos retornaram resultados DIFERENTES.")


def calcular_gols_recursao():
    """Calcula o total de gols por recursão e compara com o cálculo por repetição."""
    print("\n--- TOTAL DE GOLS POR RECURSÃO ---")
    if len(partidas) == 0:
        print("Nenhuma partida registrada; o total de gols é 0.")
        return
    gols_por_partida = []
    for p in partidas:
        gols_por_partida.append(p["gols_m"] + p["gols_v"])

    total_rec = somar_gols_recursivo(gols_por_partida)
    total_for = 0
    for g in gols_por_partida:
        total_for += g

    print(f"Gols por partida: {gols_por_partida}")
    print(f"Total de gols do campeonato (recursão): {total_rec}")
    print(f"Total de gols do campeonato (repetição): {total_for}")
    if total_rec == total_for:
        print("Comparação: os dois totais são IGUAIS.")
    else:
        print("Comparação: os totais são DIFERENTES.")


# ----------------------------------------------------------------------
# ETAPA 2 - RELATÓRIO CONSOLIDADO
# ----------------------------------------------------------------------
def relatorio_consolidado():
    """Relatório gerencial consolidado (Requisito 16)."""
    print()
    linha()
    print("RELATÓRIO GERENCIAL CONSOLIDADO")
    linha()
    qtd = len(partidas)
    t = calcular_totais()
    print(f"Total de equipes cadastradas: {len(equipes)}")
    print(f"Total de partidas realizadas: {qtd}")
    print(f"Total de gols marcados: {t['total_gols']}")

    if qtd == 0:
        print("Média de gols por partida: sem dados suficientes.")
        print("Vitórias de mandantes: 0 | Vitórias de visitantes: 0 | Empates: 0")
        print("Equipe líder, melhor ataque, melhor defesa, maior aproveitamento,")
        print("maior goleada e partida com mais gols: sem dados suficientes "
              "(nenhuma partida registrada).")
        linha()
        return

    print(f"Média de gols por partida: {t['total_gols'] / qtd:.2f}")
    print(f"Vitórias dos mandantes: {t['v_mand']}")
    print(f"Vitórias dos visitantes: {t['v_vis']}")
    print(f"Empates: {t['empates']}")

    lider = gerar_classificacao()[0]
    print(f"Equipe líder da classificação: {lider['nome']} ({lider['stats']['PTS']} pts)")
    eq = melhor_ataque()
    print(f"Equipe com melhor ataque: {eq['nome']} ({eq['stats']['GP']} gols)")
    eq = melhor_defesa()
    print(f"Equipe com melhor defesa: {eq['nome']} "
          f"({eq['stats']['GC'] / eq['stats']['PJ']:.2f} gols sofridos/jogo)")
    eq = maior_aproveitamento()
    print(f"Equipe com maior aproveitamento: {eq['nome']} ({calcular_aproveitamento(eq):.1f}%)")
    p = partida_mais_gols()
    print(f"Partida com mais gols: {descrever_partida(p)} ({p['gols_m'] + p['gols_v']} gols)")
    p = partida_maior_goleada()
    print(f"Partida com maior diferença de gols: {descrever_partida(p)} "
          f"(diferença de {abs(p['gols_m'] - p['gols_v'])})")
    linha()


# ----------------------------------------------------------------------
# PROGRAMA PRINCIPAL
# ----------------------------------------------------------------------
def main():
    """Laço principal: exibe o menu e despacha a opção escolhida."""
    executando = True
    while executando:
        exibir_menu()
        opcao = input("Informe a opção desejada: ").strip()

        match opcao:
            case "1":
                cadastrar_equipe()
            case "2":
                listar_equipes()
            case "3":
                registrar_partida()
            case "4":
                consultar_equipe()
            case "5":
                listar_resultados()
            case "6":
                exibir_classificacao()
            case "7":
                resumo_campeonato()
            case "8":
                alterar_equipe()
            case "9":
                excluir_equipe()
            case "10":
                visualizar_matriz()
            case "11":
                analise_estatistica()
            case "12":
                ranking_aproveitamento()
            case "13":
                realizar_busca_recursiva()
            case "14":
                calcular_gols_recursao()
            case "15":
                relatorio_consolidado()
            case "0":
                print("\nEncerrando o ChampPy. Até logo!")
                executando = False
            case _:
                print("  [ERRO] Opção inválida. Tente novamente.")


if __name__ == "__main__":
    main()
