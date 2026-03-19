import pandas as pd
import numpy as np


df = pd.read_csv("jogadores_corrigido33.csv")

# 2
# tratamento de resposta q usei ! igore #
print("Primeiras 5 linhas do dataset:")
print(df.head())

# 3
print(df.shape)

# 4
for i, col in enumerate(df.columns):
    print(i, col)  # mesma coisa , porem diferente #

# 5 e 6
df.info()

valores_nulos = df.isnull().sum()

print("Valores nulos por coluna:")
print(valores_nulos)

# 7
total_jogadores = df.shape[0]
print("Total de jogadores:", total_jogadores)

# 8
print(df["nome"])

# 9
colunas = ["nome", "idade", "clube", "overall"]

pd.set_option("display.max_rows", None)

print(df[colunas])

# 10
print(df[df["idade"] > 30][["nome", "idade", "clube", "posicao"]])

# 11
print(df[df["overall"] > 85][["nome", "overall", "clube", "posicao"]])

# 12
jogadores_brasil = df[df["nacionalidade"] == "Brasil"]

print("Quantidade de jogadores brasileiros:", len(jogadores_brasil))
print(jogadores_brasil[["nome", "idade", "clube", "posicao"]])

# 13
jogadores_palmeiras = df[df["clube"] == "Palmeiras"]

print(jogadores_palmeiras)

# 14
jogadores_ordenados = df.sort_values(by="overall", ascending=False)

print(jogadores_ordenados)

# 15
print(
    df.sort_values(by="valor_mercado", ascending=False)
    .head(10)[["nome", "valor_mercado"]]
)

# 16
print(
    df.sort_values(by="idade", ascending=True)
    .head(10)[["nome", "idade", "clube", "posicao", "overall"]]
)

# 17
print(
    df.sort_values(by="overall", ascending=False)
    .head(1)[["nome", "overall", "clube", "posicao"]]
)

# 18
print(
    df.sort_values(by="valor_mercado", ascending=False)
    .head(1)[["nome", "valor_mercado", "clube", "overall"]]
)

# 19
print(df["clube"].value_counts().head(1))

# 20
print(df["nacionalidade"].value_counts().head(1))
