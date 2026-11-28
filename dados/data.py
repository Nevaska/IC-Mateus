import pandas as pd
dados_fels = pd.read_excel("E:/Everything/Arca de Noé/Projetos/Python/IC Mateus/Dados/data.xlsx",
                           skiprows=1)
dados_fels.to_dict(orient="records")
dados_fels = dados_fels.to_dict(orient="records")