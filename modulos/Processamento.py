from modulos import Cálculos as c


def resultados():
    return {
        "rb_milho": c.rb_milho,
        "rb_soja": c.rb_soja,
        "rb_hectar_milho": c.rb_hectar_milho,
        "rb_hectar_soja": c.rb_hectar_soja,
        "custo_total_milho": c.custo_total_milho,
        "custo_total_soja": c.custo_total_soja,
        "custo_total_milho_hectar": c.custo_total_milho_hectar,
        "custo_total_soja_hectar": c.custo_total_soja_hectar,
        "margem_sobre_cot_milho": c.margem_sobre_cot_milho,
        "margem_sobre_cot_soja": c.margem_sobre_cot_soja,
        "taxa_de_retorno_sobre_CT_milho": c.taxa_de_retorno_sobre_CT_milho,
        "taxa_de_retorno_sobre_CT_soja": c.taxa_de_retorno_sobre_CT_soja,
        "relação_BC_milho": c.relação_BC_milho,
        "relação_BC_soja": c.relação_BC_soja,
        "índice_de_lucratividade_milho": c.índice_de_lucratividade_milho,
        "índice_de_lucratividade_soja": c.índice_de_lucratividade_soja,
    }