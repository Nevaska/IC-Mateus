import pandas as pd
import numpy as np

print("Pandas:", pd.__version__)
print("NumPy:", np.__version__)



from dados.data import dados_fels
from modulos.Entradas import coletar_entradas

inputs = coletar_entradas()
area_milho = inputs["area_milho"]
area_soja = inputs["area_soja"]
custo_indireto_milho = inputs["custo_indireto_milho"]
custo_indireto_soja = inputs["custo_indireto_soja"]

produtividade_milho = dados_fels[11]["Produtividade (sc/ha)"]
produtividade_soja = dados_fels[3]["Produtividade (sc/ha)"]
preço_milho = 57.33
preço_soja = 117.00
custos_diretos_milho_total = dados_fels[11]["Custos diretos totais (R$)"]
custos_diretos_soja_total = dados_fels[3]["Custos diretos totais (R$)"]
cot_milho = custo_indireto_milho
cot_soja = custo_indireto_soja


rb_milho = produtividade_milho * preço_milho * area_milho
rb_soja = produtividade_soja * preço_soja * area_soja
rb_hectar_milho = rb_milho / area_milho
rb_hectar_soja = rb_soja / area_soja
custo_total_milho = custos_diretos_milho_total + custo_indireto_milho
custo_total_soja = custos_diretos_soja_total + custo_indireto_soja
custo_total_milho_hectar = (custos_diretos_milho_total + custo_indireto_milho) / area_milho
custo_total_soja_hectar = (custos_diretos_soja_total + custo_indireto_soja) / area_soja
margem_sobre_cot_milho = (rb_milho - cot_milho)
margem_sobre_cot_soja = (rb_soja - cot_soja)
taxa_de_retorno_sobre_CT_milho = ((rb_milho - custo_total_milho) / custo_total_milho) * 100
taxa_de_retorno_sobre_CT_soja = ((rb_soja - custo_total_soja) / custo_total_soja) * 100
relação_BC_milho = rb_milho / custo_total_milho
relação_BC_soja = rb_soja / custo_total_soja
índice_de_lucratividade_milho = (rb_milho - custo_total_milho) / rb_milho * 100
índice_de_lucratividade_soja = (rb_soja - custo_total_soja) / rb_soja * 100

print(
    f'Receita bruta total do milho: R$ {rb_milho:,.2f}'.replace(',', 'X').replace('.', ',').replace('X', '.') + ', '
    + f'Receita bruta total da soja: R$ {rb_soja:,.2f}'.replace(',', 'X').replace('.', ',').replace('X', '.')
)

print(
    f'Receita bruta por hectare do milho: R$ {rb_hectar_milho:,.2f}'.replace(',', 'X').replace('.', ',').replace('X', '.') + ', '
    + f'Receita bruta por hectare da soja: R$ {rb_hectar_soja:,.2f}'.replace(',', 'X').replace('.', ',').replace('X', '.')
)
print(
    f'Custo total milho por hectare: R$ {custo_total_milho_hectar:,.2f}'.replace(',', 'X').replace('.', ',').replace('X', '.') + ', '
    + f'Custo total soja por hectare: R$ {custo_total_soja_hectar:,.2f}'.replace(',', 'X').replace('.', ',').replace('X', '.')
)
print(
    f'Custo total milho : R$ {custo_total_milho:,.2f}'.replace(',', 'X').replace('.', ',').replace('X', '.') + ', '
    + f'Custo total soja : R$ {custo_total_soja:,.2f}'.replace(',', 'X').replace('.', ',').replace('X', '.')
)
print(
    f'Margem sobre COT - Milho: R$ {margem_sobre_cot_milho:,.2f}'.replace(',', 'X').replace('.', ',').replace('X', '.') + ', '
    + f'Margem sobre COT - Soja: R$ {margem_sobre_cot_soja:,.2f}'.replace(',', 'X').replace('.', ',').replace('X', '.')
)
print(
    f'Taxa de retorno sobre Custo Total - Milho: {taxa_de_retorno_sobre_CT_milho:.2f}%'.replace(',', 'X').replace('.', ',').replace('X', '.') + ', '
    + f'Taxa de retorno sobre Custo Total - Soja: {taxa_de_retorno_sobre_CT_soja:.2f}%'.replace(',', 'X').replace('.', ',').replace('X', '.')
)
print(
    f'Relação B/C - Milho: {relação_BC_milho:.2f}x'.replace(',', 'X').replace('.', ',').replace('X', '.') + ', '
    + f'Relação B/C - Soja: {relação_BC_soja:.2f}x'.replace(',', 'X').replace('.', ',').replace('X', '.')
)
print(
    f'Índice de Lucratividade - Milho: {índice_de_lucratividade_milho:.2f}%'.replace(',', 'X').replace('.', ',').replace('X', '.') + ', '
    + f'Índice de Lucratividade - Soja: {índice_de_lucratividade_soja:.2f}%'.replace(',', 'X').replace('.', ',').replace('X', '.')
)
