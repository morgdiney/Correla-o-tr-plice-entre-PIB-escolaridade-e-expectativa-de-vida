import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# 1. Expandindo nosso Dataset
# Adicionei a coluna 'Expectativa_Vida'
dados = {
    'Pais': ['Brasil', 'EUA', 'Noruega', 'Moçambique', 'Coreia do Sul', 'Argentina', 'Alemanha', 'Níger', 'Japão'],
    'PIB_per_Capita_USD': [8917, 76398, 106148, 500, 32422, 10729, 48432, 533, 39000],
    'Anos_Escolaridade_Media': [7.8, 13.4, 12.9, 3.5, 12.2, 9.8, 14.1, 2.1, 12.5],
    'Expectativa_Vida': [75.5, 77.5, 83.2, 60.2, 83.5, 76.8, 81.1, 62.4, 84.6]
}

df = pd.DataFrame(dados)

# 2. Calculando a Matriz de Correlação
# O pandas precisa saber que só queremos calcular números, ignorando o nome dos países
# numeric_only=True é essencial aqui!
matriz_correlacao = df.corr(numeric_only=True)

# Exibindo os números crus no console
print(matriz_correlacao)

# 3. Visualizando com Seaborn
plt.figure(figsize=(8, 6))

sns.heatmap(
    matriz_correlacao, 
    annot=True,       # Escreve o número dentro do quadradinho
    cmap='coolwarm',  # Mapa de cores: Azul (frio/baixo) até Vermelho (quente/alto)
    vmin=-1, vmax=1,  # Trava a escala entre -1 e 1
    linewidths=0.5    # Linhas brancas para separar os quadrados
)

plt.title('Mapa de Correlação: O que influencia o que?')
plt.show()