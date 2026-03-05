#!/usr/bin/env python
# coding: utf-8

# # Lendo arquivos excel com pandas

# In[1]:


import pandas as pd


# ## Leitura "padrão":

# In[9]:


df = pd.read_excel("arquivo.xlsx")
display(df)


# ## Lendo uma planilha("aba") específica:

# In[10]:


df = pd.read_excel("arquivo.xlsx", sheet_name="Planilha2")
display(df)


# ## Lendo uma planilha("aba") específica, com índice da aba:

# In[13]:


df = pd.read_excel("arquivo.xlsx", sheet_name=1)
display(df)


# ## Selecionando as colunas, pelo índice:

# In[23]:


df = pd.read_excel("arquivo.xlsx", sheet_name="Planilha3",usecols=[0,1])
display(df)


# ## Selecionando as colunas, pelo "nome da coluna":

# In[30]:


df = pd.read_excel("arquivo.xlsx", sheet_name="Planilha3",usecols="A,C:D")
display(df)


# ## Buscando todas as informações de um arquivo:

# In[37]:


df = pd.read_excel("arquivo.xlsx", sheet_name=None)
display(df['Planilha1'])


# ## Buscando informações de uma tabela fora da célula "A1":

# In[45]:


df = pd.read_excel("arquivo.xlsx", sheet_name=3, skiprows=7, usecols=[6,7])
display(df)


# ## Buscando apenas as informações desejadas:

# In[48]:


df = pd.read_excel("arquivo.xlsx", sheet_name=4, nrows=11)
display(df)

