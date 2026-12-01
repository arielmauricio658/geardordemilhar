from collections import Counter
import random

DEZENAS_LISTA = [
    "84", "83", "88", "87","89",
    "98", "97", "94", "93","79","78",
    "76", "74", "72", "68", "67", "65",
    "64", "62", "50", "59", "58", "52",
    "51",  "49","48", "47", "45", "46",
    "43", "37", "36","34", "32", "26","24",
    "23", "21", "12", "16", "06", "07", 
    "08", 
]


def eh_vizinho(dezena: str) -> bool:
    """Retorna True se os dois dígitos da dezena tiverem diferença exata de 1."""
    a = int(dezena[0])
    b = int(dezena[1])
    return abs(a - b) == 1


def tem_dezena_repetida_valida(milhar: str) -> bool:
    """
    Permite dezena repetida (ex: '88', '66', '22', '77') no início, meio ou fim
    apenas se esse dígito aparecer EXATAMENTE 2 vezes no milhar inteiro.
    """
    contagem = Counter(milhar)
    for pos in (0, 1, 2):
        sub = milhar[pos : pos + 2]
        if sub[0] == sub[1] and contagem[sub[0]] == 2:
            return True
    return False


def milhar_valido(milhar: str, dezenas_set: set[str]) -> bool:
    dez1 = milhar[:2]
    dez2 = milhar[2:]

    # Ambas as dezenas precisam estar na lista
    if dez1 not in dezenas_set or dez2 not in dezenas_set:
        return False

    # Não permite duas dezenas vizinhas no mesmo milhar (ex: bloqueia 2398)
    if eh_vizinho(dez1) and eh_vizinho(dez2):
        return False

    # Não permite dezenas repetidas (ex: bloqueia 4949, 8888)
    if dez1 == dez2:
        return False

    # No máximo 2 dígitos iguais no milhar inteiro
    contagem = Counter(milhar)
    if max(contagem.values()) > 2:
        return False

    # Se houver repetição de dígito, só permite se formar uma dezena repetida válida
    digitos_repetidos = [dig for dig, qtd in contagem.items() if qtd == 2]
    if digitos_repetidos and not tem_dezena_repetida_valida(milhar):
        return False

    return True


def main() -> None:
    dezenas_unicas = list(dict.fromkeys(DEZENAS_LISTA))
    dezenas_set = set(dezenas_unicas)

    disponiveis = [
        f"{n:04d}"
        for n in range(10000)
        if milhar_valido(f"{n:04d}", dezenas_set)
    ]
    total = len(disponiveis)

    print(f"Dezenas ativas ({len(dezenas_unicas)}): {' '.join(dezenas_unicas)}\n")
    print(f"Total de milhares disponíveis: {total}")
    print("Pressione ENTER para gerar 10 milhares (ou Ctrl+C para sair).\n")

    while True:
        input()
        if total == 0:
            print("Nenhum milhar disponível.")
            break
        qtd = min(10, total)
        sorteados = random.sample(disponiveis, qtd)
        for m in sorteados:
            print(m)
        print()


if __name__ == "__main__":
    main()

