#!/usr/bin/env python
# coding: utf-8

# ....

# In[1]:


import pandas as pd

import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
import plotly.graph_objects as go
import numpy as np
from scipy import stats
from scipy.stats import linregress

import warnings
warnings.filterwarnings('ignore')

tabela_completa = pd.read_excel(r"PopulacaoEstados.xlsx")
display(tabela_completa)

# DHCP - Distribuição Hídrica Per Capta


# In[2]:


# Criando uma outra tabela com apenas os estados, retirando a linha do Total do Brasil

tabela_estados = tabela_completa.iloc[0:27]
display(tabela_estados)


# ## Análises das Variáveis Quantitativas População Total e DHCP:

# In[3]:


# Criando uma tabela com as Frequencias e mudando o nome de Total para População

tabela_frequencia_populacao = tabela_estados[['DHPC (m³)', 'Total']]
tabela_frequencia_populacao = tabela_frequencia_populacao.rename({'Total': 'População'}, axis=1)
tabela_frequencia_populacao = tabela_frequencia_populacao.sort_values(by='DHPC (m³)')
display(tabela_frequencia_populacao)


# ### Q1, Q2 e Q3 das Variáveis Quantitativas População Total e DHCP
# 
# ....

# In[4]:


quartis = tabela_frequencia_populacao['População'].quantile([0.25, 0.5, 0.75]).values

mediana_populacao = tabela_frequencia_populacao['População'].median()

q1_populacao = quartis[0]
q3_populacao = quartis[2]

print(f'''
O valor do Q1 da Variavel Quantitativa População é: {q1_populacao:.0f}
- O que significa que é a quantidade de população que corresponde ao valor que esta exatamente nos 25% do conjunto da variavel População
''')

print(f'''O valor do Q2 (Mediana) da Variavel Quantitativa População é: {mediana_populacao:.0f}
- O que significa que é a quantidade de população que corresponde ao valor que esta exatamente no meio (50%) do conjunto da variavel População
''')

print(f'''O valor do Q3 da Variavel Quantitativa População é: {q3_populacao:.0f}
- O que significa que é a quantidade da população que corresponde ao valor que esta exatamente nos 75% do conjunto da variavel População
''')


# ### Boxplot e valores discrepantes das Variáveis Quantitativas População Total e DHCP
# 
# ....

# In[5]:


fig = px.box(tabela_frequencia_populacao, y = "População")
fig.show()


# In[6]:


print('''
Como foi visto no Boxplot o conjunto de População possui 2 outliers,
que são valores considerados discrepantes em relação aos outros dados do conjunto, sendo eles:
 - Minas Gerais com uma população de 21.411.923
 - São Paulo com uma população de 46.649.132
''')


# ### Estudo da variabilidade dos dados das Variáveis Quantitativas População Total e DHCP
# 
# ....

# In[7]:


desvio_padrao = tabela_frequencia_populacao['População'].std()
media = tabela_frequencia_populacao['População'].mean()
coeficiente_variacao = (desvio_padrao/media) * 100
print(f'Devio Padrão: {desvio_padrao:.2f}')
print(f'Coeficiente de Variação: {coeficiente_variacao:.2f}')
print('''
Podemos concluir pelo Desvio Padrão e Coeficiente de Variação que estes dados possuem uma discrepância
e possuem muita dispersão.''')


# In[8]:


x1 = tabela_frequencia_populacao['DHPC (m³)'].values
y1 = tabela_frequencia_populacao['População'].values

res1 = stats.linregress(x1, y1)


# In[9]:


coeficiente_correlacao = res1.rvalue
coeficiente_linear = res1.intercept
coeficiente_angular = res1.slope
coeficiente_determinação = coeficiente_correlacao**2

print(f"""
Coeficiente de correlação r = {coeficiente_correlacao:.4f}
|r| é menor que 0.3, logo as duas variaveis possuem uma correlação fraca
""")

print(f"""Coeficiente linear = {coeficiente_linear:.4f}""")
print( f"""Coeficiente angular = {coeficiente_angular:.4f}""")
print(f"""Reta de regressão linear y = {res1.slope:.4f}",f" * x + {res1.intercept:.4f}
""")

print(f"""Coeficiente de determinação r^2 = {coeficiente_determinação:.4f}
Este valor informa que apenas ~{coeficiente_determinação * 100:.1f}% da variação observada na população de cada estado
é explicada pela variação da distribuição hidrica entre eles.
Isso significa que os dados possuem muita dispersão e estão pouco relacionados, significa tambem que um modelo de
regressão linear não pode prever valores coesos.
""")


# ### Estudo da correlação linear e da reta de regressão entre as Variáveis Quantitativas População Total e DHCP
# 
# ....

# In[10]:


plt.plot(x1, y1, 'o', label = 'dados')
plt.plot(x1, res1.slope*x1 + res1.intercept, 'r', label = 'reta de regressão')
plt.title('Regressão Linear Simples')
plt.legend()
plt.show()


# In[11]:


fig = px.scatter(tabela_frequencia_populacao, x = 'DHPC (m³)', y = 'População', color="População",
           trendline = "ols", template="simple_white")

fig.show()


# In[12]:


print(f"""
Como podemos analisar pelos graficos, a reta de regressão raramente passa por algum dado,
mostrandoa alta dispersão e baixa correlação entre os dados.

Esta reta não pode prever valores proximos dos valores reais, já que o Coeficiente de Determinação é:
{coeficiente_determinação* 100:.1f}%, que significa que a relação é muito pequena.
""")


# ## Análises das Variáveis Quantitativas População de Mulheres e Homens do Brasil:

# In[13]:


# Criando uma tabela para as variaveis com as respectivas frequencias

tabela_genero = tabela_estados[['Elemento', 'Total', 'Homens', 'Mulheres']]
tabela_genero = tabela_genero.sort_values(by='Homens')
display(tabela_genero)


# ### Q1, Q2 e Q3 das Variáveis Quantitativas População de Mulheres e Homens do Brasil
# 
# ....

# In[14]:


quartis = tabela_genero['Mulheres'].quantile([0.25, 0.5, 0.75]).values

mediana_fem = tabela_genero['Mulheres'].median()

q1_fem = quartis[0]
q3_fem = quartis[2]

print(f'''
O valor do Q1 da Variavel Quantitativa Mulheres é: {q1_fem:.0f}
- O que significa que é a quantidade de mulheres que corresponde ao valor que esta exatamente nos 25% do conjunto da variavel Mulheres
''')

print(f'''O valor do Q2 (Mediana) da Variavel Quantitativa Mulheres é: {mediana_fem:.0f}
- O que significa que é a quantidade de mulheres que corresponde ao valor que esta exatamente no meio (50%) do conjunto da variavel Mulheres
''')

print(f'''O valor do Q3 da Variavel Quantitativa Mulheres é: {q3_fem:.0f}
- O que significa que é a quantidade de mulheres que corresponde ao valor que esta exatamente nos 75% do conjunto da variavel Mulheres
''')


# In[15]:


quartis = tabela_genero['Homens'].quantile([0.25, 0.5, 0.75]).values

mediana_masc = tabela_genero['Homens'].median()

q1_masc = quartis[0]
q3_masc = quartis[2]

print(f'''
O valor do Q1 da Variavel Quantitativa Homens é: {q1_masc:.0f}
- O que significa que é a quantidade de homens que corresponde ao valor que esta exatamente nos 25% do conjunto da variavel Homens
''')

print(f'''O valor do Q2 (Mediana) da Variavel Quantitativa Homens é: {mediana_fem:.0f}
- O que significa que é a quantidade de homens que corresponde ao valor que esta exatamente no meio (50%) do conjunto da variavel Homens
''')

print(f'''O valor do Q3 da Variavel Quantitativa Homens é: {q3_masc:.0f}
- O que significa que é a quantidade de homens que corresponde ao valor que esta exatamente nos 75% do conjunto da variavel Homens
''')

print(f'''Podemos concluir que a maior parte da população brasileira são mulheres!
Porém, é uma pequena diferença de 2% a 3% em relação aos homens.''')


# ### Boxplot e valores discrepantes das Variáveis Quantitativas População de Mulheres e Homens do Brasil
# 
# ....

# In[16]:


fig = px.box(tabela_genero, y="Mulheres")
fig.show()


# In[17]:


print('''
Como foi visto no Boxplot o conjunto de Mulheres possui 2 outliers, são eles:
 - Minas Gerais com uma população de 10.870.474
 - São Paulo com uma população de 23.897.590
''')


# In[18]:


fig = px.box(tabela_genero, y="Homens")
fig.show()


# In[19]:


print('''
Como foi visto no Boxplot o conjunto de Homens possui 2 outliers, são eles:
 - Minas Gerais com uma população de 10.541.449
 - São Paulo com uma população de 22.751.542
''')


# ### Estudo da variabilidade dos dados das Variáveis Quantitativas População de Mulheres e Homens do Brasil
# 
# ....

# In[20]:


desvio_padrao = tabela_genero['Homens'].std()
media = tabela_genero['Homens'].mean()
coeficiente_variacao = (desvio_padrao/media) * 100
print(f'Devio Padrão: {desvio_padrao:.2f}')
print(f'Coeficiente de Variação: {coeficiente_variacao:.2f}')
print('''
Podemos concluir pelo Desvio Padrão e Coeficiente de Variação dos dados dos homens possuem uma discrepância
e possuem muita dispersão.''')


# In[21]:


desvio_padrao = tabela_genero['Mulheres'].std()
media = tabela_genero['Mulheres'].mean()
coeficiente_variacao = (desvio_padrao/media) * 100
print(f'Devio Padrão: {desvio_padrao:.2f}')
print(f'Coeficiente de Variação: {coeficiente_variacao:.2f}')
print('''
Podemos concluir pelo Desvio Padrão e Coeficiente de Variação dos dados das mulheres possuem uma discrepância
e possuem muita dispersão.''')


# In[24]:


x2 = tabela_genero['Homens'].values
y2 = tabela_genero['Mulheres'].values

res2 = stats.linregress(x2, y2)


# In[25]:


coeficiente_correlacao = res2.rvalue
coeficiente_linear = res2.intercept
coeficiente_angular = res2.slope
coeficiente_determinação = coeficiente_correlacao**2

print(f"""Coeficiente de correlação r = {coeficiente_correlacao:.4f}
|r| é de 0.99, logo as duas variaveis possuem uma correlação muito forte proxima de perfeita
""")

print(f"""Coeficiente linear = {coeficiente_linear:.4f}""")
print( f"""Coeficiente angular = {coeficiente_angular:.4f}""")
print(f"""Reta de regressão linear y = {res2.slope:.4f}",f"* x + {res2.intercept:.4f}
""")

print(f"""Coeficiente de determinação r^2 = {coeficiente_determinação:.4f}
Este valor informa que ~{coeficiente_determinação* 100:.1f}% da variação observada na população masculina de cada estado
é explicada pela variação observada na população feminina do estdo, e ao contrario tambem é verdadeiro.
Isso significa que os dados possuem pouca dispersão e estão fortemente relacionados, significa tambem que um modelo de
regressão linear pode prever valores muito coesos e quase exatos em uma previsão.
""")


# ### Estudo da correlação linear e da reta de regressão entre as Variáveis Quantitativas População de Mulheres e Homens do Brasil
# 
# ....

# In[26]:


plt.plot(x2, y2, 'o', label = 'dados')
plt.plot(x2, res2.slope*x2 + res2.intercept, 'r', label = 'reta de regressão')
plt.title('Regressão Linear Simples')
plt.legend()
plt.show()


# In[27]:


fig = px.scatter(tabela_genero, x = 'Homens', y = 'Mulheres', color="Mulheres",
           trendline = "ols", template="simple_white")

fig.show()


# In[28]:


print(f"""
Como podemos analisar pelos graficos, a reta de regressão passa por muitos dados,
mostrandoa alta correlação entre os dados.
Esta reta pode prever valores muito proximos dos valores reais, já que o Coeficiente de Determinação é:
{coeficiente_determinação* 100:.1f}%
""")


# In[ ]:




