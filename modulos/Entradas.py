from functools import cache

@cache
def coletar_entradas():
    return {
        "area_milho": float(input("Digite a área destinada ao milho (ha): ")),
        "area_soja": float(input("Digite a área destinada à soja (ha): ")),
        "custo_indireto_milho": float(input("Digite o custo indireto total do milho (R$): ")),
        "custo_indireto_soja": float(input("Digite o custo indireto total da soja (R$): ")),
    }