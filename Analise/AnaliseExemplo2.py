#!/usr/bin/env python
# coding: utf-8

# In[8]:


import pandas as pd
import plotly.express as px
import matplotlib.pyplot as plt
import seaborn as sns

tabela = pd.read_csv(r"C:\Users\User\Downloads\Stores.csv")
display(tabela)


# In[2]:


# Pegando informações gerais da tabela
print(tabela.info())


# In[3]:


# Criando um gráfico com a relação entre a quantidade de clientes diários e as vendas da loja
fig = px.scatter(tabela, x="Daily_Customer_Count", y="Store_Sales",
                 color="Store_Sales", color_continuous_scale='Inferno', hover_name='Store ID ')

fig.show()


# In[4]:


tabela_menos_sales = tabela.loc[tabela['Store_Sales'] <= 30000]
tabela_menos_sales = tabela_menos_sales.sort_values(by='Store_Sales')
display(tabela_menos_sales)


# In[5]:


tabela_coffe = pd.read_csv(r"C:\Users\User\Downloads\coffee.csv")
tabela_coffe['Date'] = pd.to_datetime(tabela_coffe['Date'], errors="coerce")
display(tabela_coffe)


# In[6]:


print(tabela_coffe.info())


# In[7]:


fig = px.scatter(tabela_coffe, x="Date", y="Close", color="Close", trendline="rolling", trendline_options=dict(window=5),
                trendline_color_override='black',)

fig.show()


# In[14]:


tabela_youtube = pd.read_excel(r"C:\Users\User\Downloads\videosYT.xlsx")

fig = sns.displot(data=tabela_youtube, x='Nº de Views', hue='Responsável', col='Responsável', rug=True)
plt.show(fig)


# In[15]:


tabela_youtube = pd.read_excel(r"C:\Users\User\Downloads\videosYT.xlsx")

fig = sns.scatterplot(data=tabela_youtube, x='Nº de Views', y='Nº de Likes', hue='Categoria', style='Responsável')
plt.show(fig)


# In[ ]:




