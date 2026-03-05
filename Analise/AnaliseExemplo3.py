#!/usr/bin/env python
# coding: utf-8

# In[2]:


import pandas as pd
import plotly.express as px

arq = r"C:\Users\User\Downloads\Vendas.xlsx"
tabela = pd.read_excel(arq)
display(tabela)


# In[3]:


faturamento = tabela['Valor Final'].sum()
qntd_produtos = tabela['Quantidade'].sum()

faturamento_BRL = f'R$ {faturamento:_.2f}'
faturamento_BRL = faturamento_BRL.replace('.',',').replace('_','.')
print(f'Faturamento total: {faturamento_BRL}')

qntd_produtos_formated = f'{qntd_produtos:_}'
qntd_produtos_formated = qntd_produtos_formated.replace('_','.')
print(f'Quantidade total de produtos vendidos: {qntd_produtos_formated}')


# In[7]:


tabela['Valor Final'].plot.box()


# In[3]:


shoppings = tabela.groupby('ID Loja').sum()
shoppings = shoppings.drop("Código Venda", axis=1)
shoppings = shoppings.drop("Valor Unitário", axis=1)
shoppings = shoppings.sort_values(by='Valor Final')
shoppings = shoppings.reset_index()
display(shoppings)


# In[4]:


fig = px.bar(shoppings, x='ID Loja', y='Valor Final',
             text_auto='.4s', color='Valor Final', height=600)

# Controlled text sizes, positions and angles
fig.update_traces(textfont_size=11, textangle=0, textposition="outside", cliponaxis=False)

fig.show()


# In[20]:


fig = px.pie(shoppings, values='Valor Final', names='ID Loja', title='Vendas por Loja',
            color_discrete_sequence=px.colors.sequential.RdBu)

fig.show()


# In[6]:


fig = px.bar(shoppings.sort_values(by='Quantidade'), x='ID Loja', y='Quantidade',
             text_auto='.4s', color='Quantidade', height=600)

# Controlled text sizes, positions and angles
fig.update_traces(textfont_size=11, textangle=0, textposition="outside", cliponaxis=False)

fig.show()


# In[15]:


produtos = tabela.groupby('Produto').sum()
produtos = produtos.drop("Código Venda", axis=1)
produtos = produtos.drop("Valor Unitário", axis=1)
produtos = produtos.sort_values(by='Valor Final')
produtos = produtos.reset_index()
display(produtos.sort_values(by='Quantidade').tail(20))


# In[12]:


fig = px.bar(produtos.tail(10), x='Produto', y='Valor Final',
             text_auto='.4s', color='Valor Final', height=600)

# Controlled text sizes, positions and angles
fig.update_traces(textfont_size=11, textangle=0, textposition="outside", cliponaxis=False)

fig.show()


# In[8]:


fig = px.box(tabela, y="Valor Final")
fig.show()


# In[ ]:




