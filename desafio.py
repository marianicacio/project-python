import pandas as pd

df = pd.read_excel("vinhos_desafio.xlsx")
df = df.drop_duplicates()
df["volume_hl"] = df["volume_hl"].fillna(df["volume_hl"].median())
df["valor_usd"] = df["valor_usd"].fillna(df["valor_usd"].median())
df["preco_medio"] = df["valor_usd"] / df["volume_hl"]
df_resumo = df.groupby(["ano", "categoria"]).agg({
    "volume_hl":"sum",
    "valor_usd":"sum",
    "preco_medio":"mean"
}).reset_index()
df_brasil = df[df["tipo_local"] != "Pais"]
df_categoria = df.groupby(["categoria"]).agg({
    "volume_hl":"sum",
    "valor_usd":"sum",
}).reset_index()

df_categoria = df_categoria.sort_values(by="valor_usd", ascending=False)

print(f"Volume movimentado por categoria: \n {df_categoria} ")

print(f"Comparação Importação vs Exportação (Valor USD): \n {df_categoria[['categoria', 'valor_usd']]}")

df_local = df.groupby(["local"]).agg({
    "valor_usd":"sum",
}).reset_index()

df_local = df_local.sort_values(by="valor_usd",ascending=False).reset_index()

print(f"Local com maior valor movimentado: \n {df_local}")

df_evolução = df.groupby("ano")["valor_usd"].sum()
df_evolução = df_evolução.sort_values(ascending=False).reset_index()

print(f"Evolução pelos anos: \n {df_evolução}")


df_tipoVinho = df.groupby(["tipo_uva"]).agg({
    "valor_usd":"sum",
}).reset_index()

df_tipoVinho = df_tipoVinho.sort_values(by="valor_usd",ascending=False).reset_index()

print(f"Diferença entre os tipos de vinho: \n {df_tipoVinho}")
df_brasil.to_excel("estados_brasil.xlsx",index=False)
df.to_excel("vinhos_tratados.xlsx", index=False)
df_local.to_excel("local.xlsx", index=False)
df_tipoVinho.to_excel("vinho.xlsx", index=False)
df_evolução.to_excel("evolução.xlsx", index=False)
df_categoria.to_excel("importacao_exportacao.xlsx", index=False)
df_resumo.to_excel("vinhos_resumo.xlsx", index=False)