#!/usr/bin/env python
# coding: utf-8

# In[1]:


import json


# In[3]:


text = str(input('texto: '))


# In[4]:


if "send" in text:
    print('enviado')

elif "read" in text:
    print('lido')
    
else:
    print('não enviado nem lido')


# In[5]:


locadora = [{'titulo':'Avengers', 'ano':'2012', 'diretor':'Joss Whedon'}, {'titulo':'Star Wars', 'ano':'1977', 'diretor':'George Lucas'}, {'titulo':'matrix', 'ano':'2012', 'diretor':'Nachotuski'}] 
print(locadora[0]) 


# In[22]:


def verificaPar(num):

    if num%2 == 0:
        return True

    else:
        return False


lista = [1, 2, 3, 4, 5]

print(list(filter(verificaPar, lista)))


# In[6]:


def soma(a): 

    result = a + 5 

    return result 


lista = [1, 2, 3, 4, 5] 

print(list(map(soma, lista))) 


# In[26]:


frase = eval('93 + 38') 

print(frase) 


# In[8]:


# Utilizando json 

dict = { 

    'nome' : 'Marcos', 

    'linguagem' : 'python', 

    'outras' : ['Javascript', 'C++', 'Dart', 'Java'], 

    'idade' : 18 

} 


for k,v in dict.items(): 
    print(k, ' : ', v) 



jsonVar = json.dumps(dict)
print(jsonVar) 


# In[9]:


class Carro(object): 

   def __init__(self, estado): 

      self.estado = estado 


bmw = Carro('semi-novo') 
print(bmw.estado) 


# In[41]:


frase='Curso em Vídeo Python'
print(frase[0])
print(frase[9:13])
print(frase[0:21:2])


# In[10]:


# List comprehension

lista_precos = [1000, 575, 2500, 200, 50, 7000]

imposto = [preco * 0.5 for preco in lista_precos if preco > 1000]

print(imposto)


# In[11]:


lst = [x for x in 'Python'] 
print(lst) 


lst = [x**2 for x in range(0,11)] 
print(lst) 


# In[1]:


faturamento = 1500
custo = 500
lucro = faturamento - custo
print(f'O lucro foi de R${lucro:,.2f}')


# In[2]:


margem = lucro / faturamento
print(f'A margem foi de {margem:.1%}')


# In[3]:


texto_lucro = f"R${lucro:_.2f}"
texto_lucro = texto_lucro.replace(".", ",").replace("_", ".")
print(f'O lucro foi de {texto_lucro}')


# In[ ]:


# - Comandos basicos
# base.head()
# base.tail(10)
# base.shape
# base.info()
# base.isnull().sum()
# base.Coluna.notnull()
# base.describe()
# base.nunique()

# media = base.Coluna.mean()
# desvio_padrao = base.Coluna.std()
# mediana = base.Coluna.median()
# moda = base.Coluna.mode()[0]


# - Verificando quantas vezes um valor é maior do que outro
# valor1 / valor2


# - Alinhando uma tabela em ordem decrescente de uma coluna
# base.sort_values(by='Coluna', ascending=False)

# - Alinhando uma tabela em ordem crescente de uma coluna
# base.sort_values(by='Coluna')


# - Criando uma nova coluna
# 1° maneira:
# tabela['ColunaNew'] = ...
# 2° maneira:
# tabela.loc[:, 'ColunaNew'] = ...

# Transformando uma coluna no index
# tabela = tabela.set_index('Coluna')


# - Deletando uma coluna
# tabela = tabela.drop("Coluna", axis=1)


# - Adicionando uma nova linha
# linha = pd.DataFrame({'coluna1':'dado1', 'coluna2':'dado2'})
# 1° maneira:
# tabela = tabela.append(linha ou linhas)
# 2° maneira:
# tabela = pd.concat([linha, tabela]).reset_index(drop = True)

# tabela = tabela.drop_duplicates()
# tabela = tabela.drop_duplicates(subset=['Coluna'])


# - Filtrando dados
# base[base.Coluna > 500]
# base[(base.Coluna1 > 1) & (base.Coluna2 > 1)].head()

# O .loc() permite fazer a busca da mesma forma acima
# base.loc[(base.Coluna1 > 1) & (base.Coluna2 > 1)].head()
# base.loc[(base.Coluna1 > 1) | (base.Coluna2 > 1), ['PassengerId','Parch','SibSp']].head()

# Já o .iloc() vai usar o índice para filtrar
# base.iloc[30:40]
# base.iloc[30:40, 3:6]

# Pegando um unico dado
# dado = (base.loc[base['Coluna1'] == 'Condição', 'Coluna2'])[indice]
# dado = (base.loc[base['Coluna1'] == 'Condição', 'Coluna2']).values[0]


# - Preenchendo ou Deletando valores vazios
# preencher com a media da coluna
# tabela = tabela['Coluna'].fillna(tabela['Coluna'].mean())
# preencher com o ultimo valor da coluna
# tabela = tabela.ffill()

# Retirando as colunas com todos os valores NaN e linhas com algum valor NaN da tabela
#tabela = tabela.dropna(how="all", axis=1)
#tabela = tabela.dropna(how="any", axis=0)


# - Agrupando valores por itens de uma coluna
# base.groupby('Coluna')
# base.groupby('Coluna').sum()
# base.groupby('Coluna')['Coluna2']
# base.groupby('Coluna')['Coluna2'].mean()


# - Mostrando correlações entre colunas
# base.corr()
# Utilizando o heatmap do seaborn para tornar essa matriz mais visual
# sns.heatmap(base.corr(), annot=True, cmap="Y1GnBu")


# - Mostrando quartis estatisticos
# base['Coluna'].plot.box()

# Utilizndo o plotly
# fig = px.box(base, y="Coluna")
# fig.show()


# - Mostrando o grafico de uma coluna
# base.Coluna.plot.bar();
# base.Coluna.plot();


# - Lidando com porcentagens
# total_items = base.Coluna.count() ou .sum()
# items = base.Coluna.value_counts()
# round((items/total_items) * 100, 2)

# base['Coluna %'] = round(base['Coluna1'] * 100 / total, 2)


# - Lidando com datas
# import datetime as dt

# base[(base.Coluna_Data >= dt.datetime(2017,11,18)) &
#       (base.Coluna_Data <= dt.datetime(2017,11,27))
#     ].groupby('Coluna_Data')

# Calculando a diferença, em dias, entre a uma data e outra
# (base.Coluna_Data1 - base.Coluna_Data2).dt.days

