#O Código automático gerado pelo PowerBI deve ser colocado logo acima. Quando adicionamos os dados das tabelas ele cria essa parte sozinho!

# Cole ou digite aqui seu código de script:

import matplotlib.pyplot as plt
import seaborn as sns

# Filtrando os dados para a cidade de São Paulo (Drill-through)
cidade_filtro = dataset[dataset['Cidade'] == 'Sao Paulo']

# Gerar gráfico para as vendas de São Paulo
plt.figure(figsize=(10, 6))
sns.barplot(x='Nome_Produto', y='Valor_Venda', data=cidade_filtro, errorbar=None)

# Adicionando título e rótulos
plt.title('Vendas por Produto - São Paulo')
plt.xlabel('Nome do Produto')
plt.ylabel('Valor das Vendas')

# Rotacionar rótulos dos produtos no eixo X
plt.xticks(rotation=45)

# Mostrar o gráfico
plt.show()
