import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns  # A estrela da vez (apelidado carinhosamente de 'sns')

# Nossos dados (Mantendo o Japão)
dados = {
    'Pais': ['Brasil', 'EUA', 'Noruega', 'Moçambique', 'Coreia do Sul', 'Argentina', 'Alemanha', 'Níger', 'Japão'],
    'PIB_per_Capita_USD': [8917, 76398, 106148, 500, 32422, 10729, 48432, 533, 39000],
    'Anos_Escolaridade_Media': [7.8, 13.4, 12.9, 3.5, 12.2, 9.8, 14.1, 2.1, 12.5]
}
df = pd.DataFrame(dados)

# Configurando o estilo visual do Seaborn (deixa o fundo mais agradável)
sns.set_theme(style="whitegrid")

plt.figure(figsize=(10, 6))

# Criando o gráfico com Regressão Linear
# O regplot já faz o scatter plot E a linha de tendência juntos
sns.regplot(
    data=df, 
    x='Anos_Escolaridade_Media', 
    y='PIB_per_Capita_USD',
    color='darkblue',
    scatter_kws={'s': 100}, # KWS = KeyWord Arguments (Aumenta o tamanho das bolinhas)
    line_kws={'color': 'red'} # Configura a cor apenas da linha
    # Alterando a cor do CI (Confidence Interval - Intervalo de Confiança)
    ,ci=None
)

plt.title('Tendência Global: Educação gera Riqueza?')
plt.xlabel('Média de Anos de Escolaridade')
plt.ylabel('PIB per Capita (USD)')

plt.show()