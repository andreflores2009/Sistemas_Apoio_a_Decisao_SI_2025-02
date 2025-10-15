


#O Código automático gerado pelo PowerBI deve ser colocado logo acima. Quando adicionamos os dados das tabelas ele cria essa parte sozinho!


# Cole ou digite aqui seu código de script:
import matplotlib.pyplot as plt
import seaborn as sns

# Verificando o nome das colunas
print(dataset.columns)

# Gerar um gráfico de barras para visualizar o valor de vendas por produto
plt.figure(figsize=(10, 6))
sns.barplot(x='Nome_Produto', y='Valor_Venda', data=dataset, errorbar=None)

# Adicionando título e rótulos
plt.title('Vendas por Produto')
plt.xlabel('Nome do Produto')
plt.ylabel('Valor das Vendas')

# Mostrar o gráfico
plt.xticks(rotation=45) # Rotaciona os nomes dos produtos para melhorar a visualização
plt.show()
