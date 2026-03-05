#!/usr/bin/env python
# coding: utf-8

# # Analise Populacional

# In[3]:


import pandas as pd

import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
import plotly.graph_objects as go

import warnings
warnings.filterwarnings('ignore')

tabela_completa = pd.read_excel(r"PopulacaoEstados.xlsx")
display(tabela_completa)

# DHCP - Distribuição Hídrica Per Capta


# In[4]:


# Criando uma outra tabela com apenas os estados, retirando a linha do Total do Brasil

tabela_estados = tabela_completa.iloc[0:27]
display(tabela_estados)


# ## Analises da Variável Qualitativa:
# 
# ### Criando a tabela com as distribuições de frequências
# ....

# In[5]:


# Pegando o total de Estados na tabela

total = tabela_estados.Status.value_counts().sum()
print(total)


# In[6]:


# Agrupando os Estados por Status, pegando assim a Frequencia Absoluta

tabela_estados.Status.value_counts()


# In[7]:


# Criando uma tabela com as Frequencias

tabela_frequencia_status = tabela_estados.Status.value_counts()
tabela_frequencia_status = pd.DataFrame(tabela_frequencia_status)
tabela_frequencia_status = tabela_frequencia_status.sort_index()

# Criando uma coluna com a Frequencia Relativa
tabela_frequencia_status['Frequencia %'] = round(tabela_frequencia_status['Status'] * 100 / total, 2)


# In[8]:


# Manipulando a tabela para colocar os Status em uma coluna nomeada e melhorando a tabela

tabela_frequencia_status = pd.DataFrame({ 'Status': tabela_frequencia_status.index,
                                         'Frequencia': tabela_frequencia_status['Status'].values,
                                         'Frequencia %': tabela_frequencia_status['Frequencia %'].values })

tabela_frequencia_status = tabela_frequencia_status.reset_index(drop=True)

display(tabela_frequencia_status)


# In[9]:


# Criando uma coluna com a Frequencia Relativa Acumulada

# Utilizando um for para somar as Frequencias Relativas
acumulada = []
for n in range(0, 6):
    if n == 0:
        acm = (tabela_frequencia_status.iloc[0, 2])
    else:
        acm = (tabela_frequencia_status.iloc[n, 2]) + acumulada[n-1]
        
    acumulada.append(acm)

tabela_frequencia_status['Freq % Acumulada'] = acumulada

display(tabela_frequencia_status)


# ### MODA da Variável Qualitativa Status
# 
# ....

# In[10]:


# MODA dos Status

moda_status = tabela_estados['Status'].mode()[0]
freq_moda = (tabela_frequencia_status.loc[(tabela_frequencia_status.Status == moda_status), 'Frequencia']).values[0]

print(f'''A MODA da Variavel Qualitativa Status é:
"{moda_status}", com {freq_moda} ocorrências.
O que significa que o status "{moda_status}" é o status que mais ocorre entre os 27 estados brasileiros.''')


# In[11]:


fig = px.box(tabela_estados, y = "Status")
fig.show()

print('O conjunto de Status não possui outliers')


# ### Gráficos da Variável Qualitativa Status
# 
# ....

# In[12]:


# Grafico de barras da % de Estados por Status

cor = sns.cubehelix_palette(6, start=2, rot=0, dark=0, light=.5) 
fig, ax = plt.subplots(figsize=(12,8))
sns.barplot(data = tabela_frequencia_status, x='Status', y='Frequencia %', palette=cor)
ax.set_xlabel("Status", size=12)
ax.set_ylabel("% de Estados do Brasil",size=12)
ax.set_title("Distribuição Hídrica no Brasil %", size=20)
plt.show()


# In[13]:


# Grafico de pizza da % de Estados por Status

cor = sns.color_palette("crest")
fig, ax = plt.subplots(figsize=(12,8))
plt.pie(data = tabela_frequencia_status, x = 'Frequencia', labels = 'Status', colors = cor, autopct='%.0f%%')
ax.set_title("Distribuição Hídrica no Brasil por Status", size=20)
plt.show()


# In[14]:


# Grafico de barras da Quantidade de Estados por Status

cores = ['#c80909', '#f77f06', '#f5fe0f', '#07e724', '#199f2a', '#014109']
fig, ax = plt.subplots(figsize=(12,8))
sns.barplot(data = tabela_frequencia_status, x='Status', y='Frequencia', palette = cores)
ax.set_xlabel("Status", size=12)
ax.set_ylabel("Quantidade de Estados",size=12)
ax.set_title("Distribuição Hídrica no Brasil por Status", size=20)
plt.show()


# In[15]:


# Grafico de barras invertido da Quantidade de Estados por Status

cor = sns.color_palette("crest")
fig, ax = plt.subplots(figsize=(12,8))
sns.barplot(
    data = tabela_frequencia_status.sort_values(by='Frequencia', ascending=False), x = "Frequencia", y = "Status",
    linewidth = 0, edgecolor = ".5", facecolor = (0, .140, .166, 1),
)
ax.set_title("Distribuição Hídrica no Brasil por Status", size=20)
plt.show()


# In[16]:


fig = px.bar(tabela_frequencia_status.sort_values(by='Frequencia', ascending=False), x='Status', y='Frequencia',
             title = "Frequencia de Status de Distribuição Hídrica", color='Frequencia', color_continuous_scale='rdylbu')
fig.show()


# ## Análises da Variável Quantitativa 1 Total:
# 
# ### Criando a tabela com as distribuições de frequências
# ....

# In[17]:


# Pegando a População Total

populacao_total = (tabela_completa.loc[tabela_completa['Elemento'] == 'BRASIL', 'Total']).values[0]
print(populacao_total)


# In[18]:


# Criando uma tabela com as Frequencias e mudando o nome de Total para População

tabela_frequencia_populacao = tabela_estados[['Elemento', 'Total']]
tabela_frequencia_populacao = tabela_frequencia_populacao.rename({'Total': 'População', 'Elemento': 'Estado'}, axis=1)
tabela_frequencia_populacao['% do Total'] = round(tabela_frequencia_populacao['População'] * 100 / populacao_total, 2)

display(tabela_frequencia_populacao)


# ### MODA, Média e Mediana da Variável Quantitativa 1
# 
# ....

# In[19]:


# MODA
moda_populacao = tabela_frequencia_populacao['População'].mode()[0]

print(f'''A Variavel Quantitativa População (Total) é Amodal, ou seja, não existe um valor que mais ocorre entre os estados brasileiros,
cada estado possui uma população diferente.
''')


# In[20]:


# Media
media_populacao = tabela_frequencia_populacao['População'].mean()

print(f'''A Média da Variavel Quantitativa População (Total) é: {media_populacao:.0f}
''')


# In[21]:


# Mediana
mediana_populacao = tabela_frequencia_populacao['População'].median()

print(f'''A Mediana da Variavel Quantitativa População (Total) é: {mediana_populacao:.0f}
O que significa que a população que corresponde ao valor do Segundo Quartil (valor que esta exatamente no meio do conjunto de populações) do conjunto de populações é {mediana_populacao:.0f}''')


# In[22]:


fig = px.box(tabela_frequencia_populacao, y = "População")
fig.show()

print('''
O conjunto de População possui 2 outliers, sendo eles:
 - Minas Gerais com uma população de 21.411.923
 - São Paulo com uma população de 46.649.132
Que são valores considerados discrepantes em relação aos outros dados do conjunto
''')


# ### Gráficos da Variável Quantitativa 1
# 
# ....

# In[23]:


# Grafico de barras da % do Total da População do Brasil por Estado

cor = sns.cubehelix_palette(27, start=2, rot=0, dark=0, light=.5) 
fig, ax = plt.subplots(figsize=(15,10))
sns.barplot(data = tabela_frequencia_populacao.sort_values(by='% do Total', ascending=False), x='Estado', y='% do Total', palette=cor)
ax.set_xlabel("Estado", size=12)
ax.set_ylabel("%",size=12)
ax.set_title("% da População Total do Brasil por Estado", size=20)
ax.bar_label(ax.containers[0])
plt.show()


# In[24]:


# Grafico de barras da População por Estado

fig = px.bar(tabela_frequencia_populacao.sort_values(by='População', ascending=False), x='Estado', y='População',
             title = "População brasileira por Estado", color='População')
fig.show()


# In[25]:


# Grafico de barras da População por Estado

fig = px.bar(tabela_frequencia_populacao.sort_values(by='População'), x='População', y='Estado', color='População',
             title = "População brasileira por Estado", color_continuous_scale='cividis')
fig.show()


# ## Análises da Variável Quantitativa 2 e 3 População de Mulheres e Homens do Brasil:
# 
# ### Criando uma tabela separando os generos
# ....

# In[26]:


# Criando uma tabela para as variaveis com as respectivas frequencias

tabela_genero = tabela_estados[['Elemento', 'Total', 'Homens', 'Mulheres']]

tabela_genero['% Homens'] = round(tabela_genero['Homens'] * 100 / tabela_genero['Total'], 2)
tabela_genero['% Mulheres'] = round(tabela_genero['Mulheres'] * 100 / tabela_genero['Total'], 2)

display(tabela_genero)


# ### MODA, Média e Mediana da Variável Quantitativa 2 e 3
# 
# ....

# In[27]:


# MODA
moda_fem = tabela_genero['% Mulheres'].mode()[0]
freq_moda = (tabela_genero.loc[(tabela_genero['% Mulheres'] == moda_fem), '% Mulheres']).count()

print(f'''A MODA da Variavel Quantitativa % Mulheres é:
{moda_fem}%, com {freq_moda} ocorrências.
O que significa que a {moda_fem}% é a % de mulheres que mais ocorre entre os 27 estados brasileiros.
''')


# In[28]:


# Media
media_fem = tabela_genero['% Mulheres'].mean()

print(f'''A Média da Variavel Quantitativa % Mulheres é: {media_fem:.0f}%
''')


# In[29]:


# Mediana
mediana_fem = tabela_genero['% Mulheres'].median()

print(f'''A Mediana da Variavel Quantitativa % Mulheres é: {mediana_fem:.0f}%
O que significa que a % de mulheres que corresponde ao valor do Segundo Quartil (valor que esta exatamente no meio do conjunto de %) do conjunto é {mediana_fem:.0f}%
''')


# In[30]:


fig = px.box(tabela_genero, y="% Mulheres")
fig.show()

print('O conjunto de % de Mulheres não possui outliers')


# In[31]:


# MODA
moda_masc = tabela_genero['% Homens'].mode()[0]
freq_moda = (tabela_genero.loc[(tabela_genero['% Homens'] == moda_masc), '% Homens']).count()

print(f'''A MODA da Variavel Quantitativa % Homens é:
{moda_masc}%, com {freq_moda} ocorrências.
O que significa que a {moda_masc}% é a % de homens que mais ocorre entre os 27 estados brasileiros.
''')


# In[32]:


# Media
media_masc = tabela_genero['% Homens'].mean()

print(f'''A Média da Variavel Quantitativa % Homens é: {media_masc:.0f}%
''')


# In[33]:


# Mediana
mediana_masc = tabela_genero['% Homens'].median()

print(f'''A Mediana da Variavel Quantitativa % Homens é: {mediana_masc:.0f}%
O que significa que a % de homens que corresponde ao valor do Segundo Quartil (valor que esta exatamente no meio do conjunto de %) do conjunto é {mediana_masc:.0f}%
''')

print(f'''Podemos concluir que a maior parte da população brasileira são mulheres!
Porém, é uma pequena diferença de 2% a 3% em relação aos homens.''')


# In[34]:


fig = px.box(tabela_genero, y="% Homens")
fig.show()

print('O conjunto de % de Homens não possui outliers')


# ### Gráficos da Variável Quantitativa 2 e 3
# 
# ....

# In[35]:


# Grafico de barras comparando a % da População por Genero

fig = px.bar(tabela_genero, x = "Elemento", y = ["% Homens", "% Mulheres"], title = "% Total da População em relação a homens e mulheres",
            labels={
                "value": "População (%)",
                "Elemento": "Estado",
                "variable": "Sexo"
            },
)
fig.show()


# In[36]:


fig = px.histogram(tabela_genero, x = "Elemento", y = ["% Homens", "% Mulheres"], barmode='group', title = "% da População em relação a homens e mulheres",
            labels={
                "value": "População (%)",
                "Elemento": "Estado",
                "variable": "Sexo"
            },
)
fig.update_yaxes(range = [40, 55])
fig.show()


# ## Análises da Variável Quantitativa 4 População por Região do Brasil:
# 
# ### Criando uma tabela separando os estados por região
# ....

# In[37]:


# Separando os estados por região

Centro_Oeste = 0
for estado in ['MT', 'GO', 'MS', 'DF']:
    Centro_Oeste = Centro_Oeste + (tabela_frequencia_populacao.loc[tabela_frequencia_populacao['Estado'] == estado, 'População']).values[0]
    

Norte = 0
for estado in ['AC', 'AM', 'AP', 'PA', 'RO', 'RR', 'TO']:
    Norte = Norte + (tabela_frequencia_populacao.loc[tabela_frequencia_populacao['Estado'] == estado, 'População']).values[0]
    

Nordeste = 0
for estado in ['AL', 'BA', 'CE', 'MA', 'PI', 'PE', 'PB', 'RN', 'SE']:
    Nordeste = Nordeste + (tabela_frequencia_populacao.loc[tabela_frequencia_populacao['Estado'] == estado, 'População']).values[0]
    

Sul = 0
for estado in ['PR', 'RS', 'SC']:
    Sul = Sul + (tabela_frequencia_populacao.loc[tabela_frequencia_populacao['Estado'] == estado, 'População']).values[0]
    

Sudeste = 0
for estado in ['ES', 'MG', 'RJ', 'SP']:
    Sudeste = Sudeste + (tabela_frequencia_populacao.loc[tabela_frequencia_populacao['Estado'] == estado, 'População']).values[0]
    

tabela_regioes = {
    'Região': ['Norte', 'Nordeste', 'Centro Oeste', 'Sul', 'Sudeste'],
    'População': [Norte, Nordeste, Centro_Oeste, Sul, Sudeste]
}

tabela_regioes = pd.DataFrame(tabela_regioes)
display(tabela_regioes)


# ### Criando a tabela com as distribuições de frequências
# ....

# In[38]:


# Criando uma coluna para a Frequencia Acumulada
acumulada = []
for n in range(0, 5):
    if n == 0:
        acm = (tabela_regioes.iloc[0, 1])
    else:
        acm = (tabela_regioes.iloc[n, 1]) + acumulada[n-1]
        
    acumulada.append(acm)

tabela_regioes['P. Acumulada'] = acumulada


populacao_total = (tabela_completa.loc[tabela_completa['Elemento'] == 'BRASIL', 'Total']).values[0]


# Criando uma coluna para a Frequencia Relativa
tabela_regioes['% do Total'] = round(tabela_regioes['População'] * 100 / populacao_total, 2)


# Criando uma coluna para a Frequencia Relativa Acumulada
acumulada = []
for n in range(0, 5):
    if n == 0:
        acm = (tabela_regioes.iloc[0, 3])
    else:
        acm = (tabela_regioes.iloc[n, 3]) + acumulada[n-1]
        
    acumulada.append(acm)

tabela_regioes['% Acumulada'] = acumulada


display(tabela_regioes)


# ### MODA, Média e Mediana da Variável Quantitativa 4
# 
# ....

# In[39]:


# MODA
print(f'''A Variavel Quantitativa População por Região é Amodal, ou seja, não existe um valor que mais ocorre entre as regiões brasileiras, cada região possui uma população diferente.
''')


# In[40]:


# Media
media_populacao = tabela_regioes['População'].mean()

print(f'''A Média da Variavel Quantitativa População por Região é: {media_populacao:.0f}
''')


# In[41]:


# Mediana
mediana_populacao = tabela_regioes['População'].median()

print(f'''A Mediana da Variavel Quantitativa População por Região é: {mediana_populacao:.0f}
O que significa que a população que corresponde ao valor do Segundo Quartil (valor que esta exatamente no meio do conjunto de populações das regiões) do conjunto é {mediana_populacao:.0f}''')


# In[42]:


fig = px.box(tabela_regioes, y="População")
fig.show()

print('O conjunto de regiões não possui outliers')


# ### Gráficos da Variável Quantitativa 4
# 
# ....

# In[43]:


# Grafico de barras da % da População por Região

cor = sns.color_palette("crest")
fig, ax = plt.subplots(figsize=(12,8))
sns.barplot(data = tabela_regioes.sort_values(by='% do Total', ascending=False), x = 'Região', y = '% do Total', palette = cor)
ax.set_xlabel("Região", size=12)
ax.set_ylabel("%",size=12)
ax.set_title("% da População Total do Brasil por Região", size = 20)
plt.show()


# In[44]:


# Grafico de pizza da % da População por Região

cor = sns.color_palette("rocket_r")
fig, ax = plt.subplots(figsize=(12,8))
plt.pie(data = tabela_regioes, x = '% do Total', labels = 'Região', colors = cor, autopct='%.0f%%')
ax.set_title("Distribuição da População do Brasil por Região", size=20)
plt.show()


# In[45]:


# Grafico de barras invertido da População por Região

fig = px.bar(tabela_regioes.sort_values(by='População'), x='População', y='Região', color='População', color_continuous_scale='blugrn',
             title = "População do Brasil por Região")
fig.show()


# In[ ]:




