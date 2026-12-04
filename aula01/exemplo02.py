import pandas as pd

#pip install openpyxl para ler arquivos do excel

df_vendas = pd.read_excel('./aula01/vendas_eletronicos.xlsx')
print(df_vendas.head(10))

print('\nMaior faturamento total: ')
print(df_vendas['Faturamento Total (R$)'].max())

