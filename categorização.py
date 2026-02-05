import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# 1. Dados e DataFrame
dados = {
    'Pais': ['Brasil', 'EUA', 'Noruega', 'Moçambique', 'Coreia do Sul', 'Argentina', 'Alemanha', 'Níger', 'Japão'],
    'PIB_per_Capita_USD': [8917, 76398, 106148, 500, 32422, 10729, 48432, 533, 39000],
    'Anos_Escolaridade_Media': [7.8, 13.4, 12.9, 3.5, 12.2, 9.8, 14.1, 2.1, 12.5],
    'Expectativa_Vida': [75.5, 77.5, 83.2, 60.2, 83.5, 76.8, 81.1, 62.4, 84.6],
    'Continente': ['América do Sul', 'América do Norte', 'Europa', 'África', 'Ásia', 'América do Sul', 'Europa', 'África', 'Ásia']
}
df = pd.DataFrame(dados)

# 2. Agrupamento e Ordenação
df_continentes = df.groupby('Continente').mean(numeric_only=True).reset_index()
df_continentes = df_continentes.sort_values(by='Anos_Escolaridade_Media', ascending=False)

# 3. Visualização
plt.figure(figsize=(10, 6))

ax = sns.barplot(  # Guardamos o gráfico na variável 'ax' (axes) para facilitar
    data=df_continentes,
    x='Continente',
    y='Anos_Escolaridade_Media',
    palette='magma',
    order=df_continentes['Continente']
)

# --- AQUI ESTÁ A MÁGICA DOS NÚMEROS ---
# enumerate funciona assim: ele devolve a Posição (0, 1, 2...) e a Linha de dados
for i, (index, row) in enumerate(df_continentes.iterrows()):
    # i = Posição da barra no eixo X (0 é a primeira barra à esquerda)
    # row['Anos...'] = A altura da barra (o valor numérico)
    
    plt.text(
        x=i,                              # Posição horizontal (0, 1, 2, 3...)
        y=row['Anos_Escolaridade_Media'] + 0.2, # Posição vertical (Valor + um espacinho para não colar na barra)
        s=f"{row['Anos_Escolaridade_Media']:.2f}", # O texto formatado (2 casas decimais)
        ha='center',                      # Alinhamento horizontal (centralizado na barra)
        color='black',
        fontweight='bold'
    )
# --------------------------------------

plt.title('Ranking de Escolaridade por Continente')
plt.ylabel('Anos de Estudo (Média)')
plt.ylim(0, 16) # Espaço extra no topo para caber os números
plt.show()