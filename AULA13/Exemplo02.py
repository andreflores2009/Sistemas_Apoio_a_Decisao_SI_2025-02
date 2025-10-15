#O Código automático gerado pelo PowerBI deve ser colocado logo acima. Quando adicionamos os dados das tabelas ele cria essa parte sozinho!

# Cole ou digite aqui seu código de script:

import matplotlib.pyplot as plt
import seaborn as sns

# Pivot table para resumir as vendas por Produto e Cidade
pivot_vendas = dataset.pivot_table(index='Nome_Produto', columns='Cidade', values='Valor_Venda', aggfunc='sum')
#aggfunc: É o parâmetro que define qual função será usada para agregar (ou resumir) os dados #quando houver várias ocorrências que precisam ser combinadas.
#'sum': Especifica que os valores serão somados. Ou seja, se houver várias entradas de vendas para #o mesmo produto em uma mesma cidade, elas serão somadas na tabela final.

# Plotando o gráfico de barras empilhadas para mostrar vendas por produto e cidade
pivot_vendas.plot(kind='bar', stacked=True, figsize=(12, 8))

# Título e rótulos
plt.title('Vendas por Produto e Cidade')
plt.xlabel('Nome do Produto')
plt.ylabel('Valor Total das Vendas')
plt.legend(title='Cidade')

# Exibindo o gráfico
plt.xticks(rotation=45)
plt.show()
