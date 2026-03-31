import pandas as pd

dados = pd.read_csv('db.csv')
db = pd.DataFrame(dados)
print(db)

dados_2 = ['joao','manga','carro']

multiplicador = 10