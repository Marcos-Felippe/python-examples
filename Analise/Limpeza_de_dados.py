#!/usr/bin/env python
# coding: utf-8

# # Limpando os dados da nossa base
# 
# ### Importando a base de clientes de um banco com o resultado do pagamento ou não de um empréstimo

# In[1]:


import pandas as pd
import re

base = pd.read_excel(r"C:\Users\User\Downloads\ChavesClientes.xlsx",sheet_name = "base")

base.head()


# **Verificando a cardinalidade desses dados**

# In[4]:


base.groupby(["Pagamento","ChaveSituacao"])["Pagamento"].count()


# ### Ao analisar essa base, percebemos que existe uma alta cardinalidade e por isso precisamos tratar esses dados
# 
# - Ao mapear com o responsável pela área, ele informou o que representa cada coluna:
#     - ChaveSituacao: formado por:
#         - Idade do cliente (a idade mínima para ser cliente é 18 anos)
#         - Gênero do cliente:
#             - M: Masculino
#             - F: Feminino
#         - Estado civil do cliente:
#             - S: solteiro
#             - C: casado
#             - D: divorciado
#             - V: viúvo
#     - ClassRisco: formado por:
#         - Classificação do cliente como (A,B,C) e indicador (+,- ou vazio)
#         - Cor do cliente de acordo com um modelo de churn interno da empresa
#     - CatCliente: formado por:
#         - Categoria do cartão: qual o tipo de cartão do cliente:
#             - Basic
#             - Black
#             - Platinum
#         - Categoria VIP: categoria do cliente VIP (caso exista)
#             - Alpha
#             - Beta

# **Podemos começar tratando simplesmente separando a string da coluna**

# In[12]:


texto = '32FC'
texto[2:3]


# In[13]:


# Separando cada string que representa um dado da coluna "ChaveSituacao" em novas colunas
base['Idade'] = base.ChaveSituacao.str[:2]
base['Genero'] = base.ChaveSituacao.str[2:3]
base['EstadoCivil'] = base.ChaveSituacao.str[-1]

base.head()


# In[14]:


base.groupby(["Pagamento","EstadoCivil"])["Pagamento"].count()


# **Podemos também fazer o split (divisão) de um valor baseado em um delimitador**

# In[15]:


texto = 'Basic-Alpha'
texto.split('-')


# In[35]:


# fazendo o split (divisão) dos dados da coluna "CatCliente" baseado em um delimitador e colocando em em novas colunas
base['Categoria'] = base.CatCliente.str.split('-').str.get(0)
base['CatVIP'] = base.CatCliente.str.split('-').str.get(1)

base.head()


# **Caso a gente não consiga separar pela posição do texto ou por um delimitador, ainda temos a opção de usar o Regex**

# In[17]:





# In[20]:


re.findall('Marcos','meu nome é Marcos')


# - Regex:
#     - ^: Começa com
#     - $: Termina com
#     - *: O último caracter repetido 0 ou mais vezes
#     - +: O último caracter repetido 1 ou mais vezes
#     - ?: O último caracter repetido 0 ou 1 vez
#     - [A-Z]: qualquer valor em maiúsculo

# In[22]:


# Buscando Marcos no texto abaixo
re.findall('M*rcos','meu nome é Mrcos')


# In[23]:


# Verificando se começa ou termina com um caracter (usando ˆ, $)
re.findall('^Marcos','meu nome é Marcos')


# In[27]:


# Verificando se existe parte da palavra Marcos (usando *, +, ?)
re.findall('Mar+cos','meu nome é Marcos')


# In[28]:


# Buscando por letras maiúsculas
re.findall('[A-Z]+\w{5}','meu nome é Marcos')


# In[29]:


base.head()


# In[84]:


# Buscando agora a classificação do cliente dentro da coluna "ClassRisco"
re.findall('^[A-Z][^A-Za-z]?','AAmarelo')


# In[30]:


# Pegando a classificação do cliente dentro da coluna "ClassRisco" em cada linha utilizando uma lambda function e adicionando em outra coluna 
base['Risco'] = base.ClassRisco.apply(lambda x: re.findall('^[A-Z][^A-Za-z]?',x)[0])

base.head()


# In[31]:


base.info()


# **Transformando a coluna 'Idade' em numérico**

# In[33]:


# Transformando a coluna 'Idade' em numérico
base['Idade'] = pd.to_numeric(base['Idade'])

base.info()


# **Por fim, tratando os valores vazios**

# In[34]:


# Por fim, tratando os valores vazios
base.loc[base.CatVIP.isnull(), "CatVIP"] = "Comum"

base.info()


# **Agora podemos criar uma nova base apenas com as colunas que acabamos de criar**

# In[99]:


base.groupby(["Pagamento","Risco"])["Pagamento"].count()

