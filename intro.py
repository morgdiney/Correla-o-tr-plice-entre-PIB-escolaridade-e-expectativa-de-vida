import pandas as pd
import matplotlib.pyplot as plt

# Recriando os dados com o seu acréscimo (Japão)
dados = {
    'Pais': ['Brasil', 'EUA', 'Noruega', 'Moçambique', 'Coreia do Sul', 'Argentina', 'Alemanha', 'Níger', 'Japão'],
    'PIB_per_Capita_USD': [8917, 76398, 106148, 500, 32422, 10729, 48432, 533, 39000],
    'Anos_Escolaridade_Media': [7.8, 13.4, 12.9, 3.5, 12.2, 9.8, 14.1, 2.1, 12.5]
}

df = pd.DataFrame(dados)

# Configuração do gráfico
plt.figure(figsize=(10, 6)) # Aumentei um pouco para caber os nomes

plt.scatter(
    x=df['Anos_Escolaridade_Media'], 
    y=df['PIB_per_Capita_USD'], 
    color='green', # A cor que você escolheu no desafio anterior
    s=100,         # 's' é size. Aumentei as bolinhas para destacar
    alpha=0.6      
)

# --- AQUI ESTÁ A MÁGICA DOS NOMES ---
# Lógica: Para cada linha 'i' no tamanho do nosso DataFrame...
for i in range(len(df)):
    # Se o PIB for maior que 10000, vamos colocar o nome do país em preto
    if df['PIB_per_Capita_USD'][i] > 10000:
        cor = 'black'
    else:
        cor = 'red' # Se for menor ou igual a 10000, o nome do país vai ser vermelho (para destacar os mais pobres)

    plt.annotate(
        df['Pais'][i],                                     # O texto que queremos escrever (Nome do País)
        (df['Anos_Escolaridade_Media'][i], df['PIB_per_Capita_USD'][i]), # A posição (X, Y) do ponto
        textcoords="offset points", # Dizemos que vamos mover o texto um pouco em relação ao ponto
        xytext=(5, 5),              # Movemos 5 pixels para direita e 5 para cima (para não ficar em cima da bola)
        ha='left',                  # Alinhamento horizontal a esquerda
        color=cor                   # Aqui está a mágica: usamos a cor definida acima
    )
# ------------------------------------

plt.title('Relação: Escolaridade vs. Riqueza (Com Rótulos)')
plt.xlabel('Média de Anos de Escolaridade')
plt.ylabel('PIB per Capita (USD)')
plt.grid(True, linestyle='--', alpha=0.3)

plt.show()