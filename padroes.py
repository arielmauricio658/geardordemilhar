import random
from itertools import combinations


def atende_padrao(milhar: str, dist_proxima: int = 2, dist_grande: int = 6) -> bool:
    digitos = [int(ch) for ch in milhar]

    # 1. Metade: algum dígito é exatamente metade do outro (em qualquer posição)
    tem_metade = any(
        a == b * 2 or b == a * 2
        for a, b in combinations(digitos, 2)
    )
    if not tem_metade:
        return False

    # 2. Próximo / vizinho: diferença até dist_proxima, incluindo iguais (em qualquer posição)
    tem_proximo = any(
        abs(a - b) <= dist_proxima
        for a, b in combinations(digitos, 2)
    )
    if not tem_proximo:
        return False

    # 3. Grande distância: diferença a partir de dist_grande (em qualquer posição)
    tem_distante = any(
        abs(a - b) >= dist_grande
        for a, b in combinations(digitos, 2)
    )
    if not tem_distante:
        return False

    return True


def filtrar_universo_10k(dist_proxima: int = 2, dist_grande: int = 6) -> list[str]:
    return [
        f"{n:04d}"
        for n in range(10000)
        if atende_padrao(f"{n:04d}", dist_proxima=dist_proxima, dist_grande=dist_grande)
    ]


def main():
    dist_proxima = 2
    dist_grande = 6

    pool = filtrar_universo_10k(dist_proxima=dist_proxima, dist_grande=dist_grande)
    print(f"Universo total: 10.000 | Filtrados: {len(pool)}")
    print("Pressione ENTER para gerar 10 milhares ou digite 'sair' para encerrar.\n")

    mao = 1
    while True:
        comando = input(f"[Mão {mao}] ENTER para gerar (ou 'sair'): ").strip().lower()
        if comando in ("sair", "exit", "q"):
            print("Encerrado.")
            break

        if len(pool) < 10:
            print("Atenção: o filtro deixou menos de 10 milhares disponíveis.")
            continue

        sorteados = random.sample(pool, 10)
        print("\n".join(sorteados))
        print()
        mao += 1


if __name__ == "__main__":
    main()

