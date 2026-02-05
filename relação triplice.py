import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Nossos dados fiéis
dados = {
    'Pais': ['Brasil', 'EUA', 'Noruega', 'Moçambique', 'Coreia do Sul', 'Argentina', 'Alemanha', 'Níger', 'Japão'],
    'PIB_per_Capita_USD': [8917, 76398, 106148, 500, 32422, 10729, 48432, 533, 39000],
    'Anos_Escolaridade_Media': [7.8, 13.4, 12.9, 3.5, 12.2, 9.8, 14.1, 2.1, 12.5],
    'Expectativa_Vida': [75.5, 77.5, 83.2, 60.2, 83.5, 76.8, 81.1, 62.4, 84.6]
}

df = pd.DataFrame(dados)

sns.set_theme(style="whitegrid")
plt.figure(figsize=(10, 6))

# O Scatterplot do Seaborn vira um Bubble Plot usando os argumentos 'size' e 'hue'
sns.scatterplot(
    data=df,
    x='Anos_Escolaridade_Media',
    y='Expectativa_Vida',
    size='PIB_per_Capita_USD',  # O tamanho da bola depende do PIB
    hue='PIB_per_Capita_USD',   # A cor TAMBÉM depende do PIB (para reforçar)
    sizes=(50, 500),                 # Controle do tamanho: mínimo 50px, máximo 500px
    palette='viridis',               # Mapa de cores moderno
    alpha=0.7
)

# Adicionando nomes (Truque que já aprendemos)
for i in range(len(df)):
    plt.annotate(
        df['Pais'][i], 
        (df['Anos_Escolaridade_Media'][i], df['Expectativa_Vida'][i]),
        xytext=(0, 10), 
        textcoords='offset points',
        ha='center',
        fontsize=9
    )

plt.title('A Tríade do Desenvolvimento: PIB x Vida x Educação (Tamanho)')
plt.xlabel('Anos de Escolaridade (Média)')
plt.ylabel('Expectativa de Vida (Anos)')

# Move a legenda para fora do gráfico para não atrapalhar
plt.legend(bbox_to_anchor=(1.05, 1), loc='upper left', title="PIB per Capita (USD)")

plt.tight_layout() # Ajusta as margens automaticamente
plt.show()