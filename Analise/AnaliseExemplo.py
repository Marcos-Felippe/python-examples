#!/usr/bin/env python
# coding: utf-8

# In[1]:


import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px

import warnings
warnings.filterwarnings('ignore')

tabela = pd.read_csv(r"C:\Users\User\Downloads\telecom_users.csv")
display(tabela)


# ### Fazendo a melhoria e limpeza da base

# In[2]:


# Pegando informações gerais da tabela
print(tabela.info())


# In[3]:


# Transformando a coluna TotalGasto, de object para float, para poder trata-lo posteriormente
tabela['TotalGasto'] = pd.to_numeric(tabela['TotalGasto'], errors="coerce")
print(tabela.info())


# In[4]:


# Retirando a coluna Unnamed: 0 da tabela
tabela = tabela.drop("Unnamed: 0", axis=1)
print(tabela.info())


# In[5]:


# Retirando as colunas com todos os valores NaN e linhas com algum valor NaN da tabela
tabela = tabela.dropna(how="all", axis=1)
tabela = tabela.dropna(how="any", axis=0)
print(tabela.info())


# ### Fazendo a primeira analise

# In[6]:


sns.heatmap(tabela.corr())


# In[9]:


# Pegando apenas algumas colunas com uma condição especifica
relacao_meses_gastos = tabela.loc[tabela['Churn'] == 'Nao', ['MesesComoCliente', 'ValorMensal', 'TotalGasto']]
display(relacao_meses_gastos)
print('''
-------
''')
print(relacao_meses_gastos.describe())


# In[11]:


relacao_meses_gastos = relacao_meses_gastos.groupby('MesesComoCliente').sum()
relacao_meses_gastos = relacao_meses_gastos[['TotalGasto']]
display(relacao_meses_gastos)


# ### Fazendo a segunda analise

# In[18]:


# Contando valores iguais da coluna Churn
print(tabela['Churn'].value_counts())
print('-------')
print(tabela['Churn'].value_counts(normalize=True).map("{:.1%}".format))

print('''
-------
''')

# Contando valores iguais da coluna Genero
print(tabela['Genero'].value_counts())
print('-------')
print(tabela['Genero'].value_counts(normalize=True).map("{:.1%}".format))


# In[20]:


# Criando um novo DataFrame para relacionar os generos e algumas outras colunas
relacao_genero_gastos = tabela[['Genero', 'Aposentado', 'Casado', 'Dependentes', 'Churn', 'TotalGasto']]

# Função para transformar as colunas de string em numeros para poder soma-los
def turn_column_numeric(column):
    relacao_genero_gastos.loc[relacao_genero_gastos[column]=='Sim', column] = "1"
    relacao_genero_gastos.loc[relacao_genero_gastos[column]=='Nao', column] = "0"
    relacao_genero_gastos[column] = pd.to_numeric(relacao_genero_gastos[column], errors="coerce")

turn_column_numeric('Casado')
turn_column_numeric('Dependentes')
turn_column_numeric('Churn')

# Criando uma coluna Quantidade com todos os valores iguais a 1 para somar o total de clientes de cada genero
relacao_genero_gastos['Quantidade'] = relacao_genero_gastos['Churn'].replace(0, 1)

# Pegando as quantidades de homens e mulheres - tanto ativos como cancelados
# feminino = tabela.loc[tabela['Genero'] == 'Feminino'].count().values
# masculino = tabela.loc[tabela['Genero'] == 'Masculino'].count().values
# Criando uma coluna Quantidade com o valor na lista quantidade
# quantidade = [feminino[0], masculino[0]]
# relacao_genero_gastos['Quantidade'] = quantidade

relacao_genero_gastos = relacao_genero_gastos.groupby('Genero').sum()

relacao_genero_gastos = relacao_genero_gastos.reset_index()

display(relacao_genero_gastos)


# In[22]:


cor = sns.color_palette("crest")
fig, ax = plt.subplots(figsize=(15,10))
sns.barplot(data = relacao_genero_gastos, x='Genero', y='Churn', palette=cor)
ax.set_title("Relação Genero Churn", size=20)
ax.bar_label(ax.containers[0])
plt.show()


# In[26]:


# Gerando um graficos com a biblioteca Matplotlib:
qntd_por_genero = relacao_genero_gastos['Quantidade'].values
genero = relacao_genero_gastos.index

figure = plt.figure(figsize=(20,3))
figure.suptitle('Relação Genero-Quantidade')

figure.add_subplot(131)
# Gerando um grafico de barras para a Relação Genero-Quantidade
plt.bar(genero, qntd_por_genero)
plt.yticks([500, 100, 2000, 3000, 3500])
plt.xlabel('Genero')
plt.ylabel('Quantidade')
plt.title('Teste Plot')
plt.grid(axis='y')

figure.add_subplot(133)
# Gerando um grafico de barras para a Relação Genero-Quantidade
plt.bar(genero, qntd_por_genero)
plt.yticks([500, 100, 2000, 3000, 3500])
plt.xlabel('Genero')
plt.ylabel('Quantidade')
plt.title('Teste Plot 2')
plt.grid(axis='y')
plt.axis(ymin=2000)

figure.add_subplot(132)
# Gerando um grafico de pizza para a Relação Genero-Quantidade
labels = ['Feminino', 'Masculino']
plt.pie(qntd_por_genero, labels=labels, colors=['c', '#0343DF'])
#plt.legend()

plt.show()


# ### Fazendo a segunda analise

# In[24]:


# Criando uma tabela somente para os serviços para analisar os serviços e suas quantidades de assinantes
servicos = tabela[['ServicoTelefone','MultiplasLinhas','ServicoInternet','ServicoSegurancaOnline','ServicoBackupOnline',
            'ProtecaoEquipamento','ServicoSuporteTecnico','ServicoStreamingTV','ServicoFilmes']]

servicos = servicos.replace('SemInternet','Nao')

display(servicos)


# In[25]:


# Pegando a quantidade de serviçoes assinados
lista_servicos = []
quantidade_servicos = []

for col in servicos.columns:
    lista_servicos.append(col)

    if col == 'ServicoInternet':
        servico_qntd = servicos.loc[servicos[col] == 'Nao'].count().values[0]
        servico_qntd = len(servicos) - servico_qntd
        quantidade_servicos.append(servico_qntd)
    
    else:
        servico_qntd = servicos.loc[servicos[col] == 'Sim'].count().values[0]
        quantidade_servicos.append(servico_qntd)

# Criando um novo DataFrame
dados_servicos = {
    'Servicos': lista_servicos,
    'Assinantes': quantidade_servicos
}

tabela_servicos = pd.DataFrame(dados_servicos)

# Ordenando os itens da tabela em ordem decrescente
tabela_servicos = tabela_servicos.sort_values(by='Assinantes', ascending=False)

display(tabela_servicos)


# In[34]:


cores = ['#057b40', '#057b40', '#057b40', '#057b40', '#057b40', '#057b40']
fig, ax = plt.subplots(figsize=(10,8))
sns.barplot(data = tabela_servicos, x='Servicos', y='Assinantes', palette=cores)
ax.set_xticklabels(p.get_xticklabels(), rotation = 45, horizontalalignment = "right")
ax.set_xlabel("Servicos", size=12)
ax.set_ylabel("Assinantes",size=12)
ax.set_title("Relação Assinantes por serviço", size=20)
plt.show()


# In[32]:


# Criando gráficos com a biblioteca Plotly para a Relação Assinantes por serviço:
fig = px.pie(tabela_servicos, values='Assinantes', names='Servicos', title='Relação Assinantes por serviço',
            color_discrete_sequence=px.colors.sequential.RdBu)

fig.show()


# In[33]:


fig = px.bar(tabela_servicos, x='Servicos', y='Assinantes',
             text_auto='.4s', color='Assinantes', height=600, color_continuous_scale='rdylbu')

# Controlled text sizes, positions and angles
fig.update_traces(textfont_size=11, textangle=0, textposition="outside", cliponaxis=False)

fig.show()


# In[ ]:




