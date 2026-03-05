#!/usr/bin/env python
# coding: utf-8


# In[1]:


import pandas as pd


# In[2]:


# Base de salários de 13 pessoas
empresa1 = {
    'assistente1': 1000,
    'assistente2': 1080,
    'analista1': 1500,
    'analista2': 1520,
    'analista3': 1600,
    'analista4': 1670,
    'coordenador1': 2640,
    'coordenador2': 2730,
    'coordenador3': 2710,
    'gerente1': 5000,
    'gerente2': 5000,
    'CEO': 57000
}

empresa2 = {
    'assistente1': 3000,
    'assistente2': 3000,
    'analista1': 4200,
    'analista2': 4200,
    'analista3': 4200,
    'analista4': 4200,
    'coordenador1': 6000,
    'coordenador2': 6000,
    'coordenador3': 6000,
    'gerente1': 8000,
    'gerente2': 8000,
    'CEO': 15000
}


# In[3]:


empresa1 = pd.DataFrame(empresa1.items(), columns=['Cargo', 'Salário'])
empresa2 = pd.DataFrame(empresa2.items(), columns=['Cargo', 'Salário'])


# ## Média e Desvio Padrão

# In[10]:


media_salario1 = empresa1.Salário.mean()
print('Empresa 1 - Salário: {:.2f}'.format(media_salario1))
media_salario2 = empresa2.Salário.mean()
print('Empresa 2 - Salário: {:.2f}'.format(media_salario2))

desvio_padrao1 = empresa1.Salário.std()
print('Empresa 1 - Desvio Padrão: {:.2f}'.format(desvio_padrao1))
desvio_padrao2 = empresa2.Salário.std()
print('Empresa 2 - Desvio Padrão: {:.2f}'.format(desvio_padrao2))


# ## Mediana

# In[5]:


mediana_salario1 = empresa1.Salário.median()
print('Empresa 1 - Salário: {:.2f}'.format(mediana_salario1))
mediana_salario2 = empresa2.Salário.median()
print('Empresa 2 - Salário: {:.2f}'.format(mediana_salario2))


# ## Moda

# In[6]:


moda_salario1 = empresa1.Salário.mode()[0]
print('Empresa 1 - Salário: {:.2f}'.format(moda_salario1))
moda_salario2 = empresa2.Salário.mode()[0]
print('Empresa 2 - Salário: {:.2f}'.format(moda_salario2))


# # O que é média, mediana e moda?

# In[7]:


import matplotlib.pyplot as plt


# In[8]:


valores = {
    'lista1': [1,5,7,9,100] # valores: 5, 7 -> 9 -> 1 -> 100
}

valores = pd.DataFrame(valores)


# In[9]:


media = valores.lista1.mean()

plt.hist(valores.lista1);
plt.axvline(x=media, color='r', linestyle='-')
plt.show()

print('média: '+ str(media))


# In[32]:


valores = {
    'lista2': [1,5,7,7,9,13,100] # valores: 5, 7 -> 7 -> 9 -> 1 -> 13 -> 100
}

valores = pd.DataFrame(valores)


# In[33]:


media = valores.lista2.mean()
mediana = valores.lista2.median()
moda = valores.lista2.mode()
desvio_padrao = valores.lista2.std()

plt.hist(valores.lista2);
plt.axvline(x=media, color='r', linestyle='-')
plt.axvline(x=mediana, color='b', linestyle='-')
plt.axvline(x=moda[0], color='g', linestyle='-')
plt.show()

print('média: '+ str(media))
print('mediana: '+ str(mediana))
print('moda: '+ str(moda))
print('desvio padrão: '+ str(desvio_padrao))


# In[34]:


x = range(0,len(valores.lista2))

plt.scatter(x,valores.lista2)
plt.axhline(y=media, color='r', linestyle='-')
plt.show()


# # Analisando a base de salários

# In[35]:


# Base de salários de 13 pessoas
salarios = {
    'funcionario': [1,2,3,4,5,6,7,8,9,10,11,12],
    'cargos': ['assistente1','assistente2','analista1','analista2','analista3','analista4','coordenador1','coordenador2','coordenador3','gerente1','gerente2','CEO'],
    'empresa1': [1000,1080,1500,1520,1600,1670,2640,2730,2710,5000,5000,57000],
    'empresa2': [3000,3000,4200,4200,4200,4200,6000,6000,6000,8000,8000,15000]
}

salarios = pd.DataFrame(salarios)


# In[36]:


salarios.describe()


# In[37]:


salarios.empresa2.plot();
salarios.empresa1.plot();


# In[38]:


salarios.empresa1.hist();


# In[39]:


salarios.empresa2.hist();


# In[40]:


salarios.plot.scatter('funcionario','empresa1');


# In[41]:


salarios.plot.scatter('funcionario','empresa2');


# In[42]:


salarios.empresa1.plot(kind='box');


# In[43]:


salarios.empresa2.plot(kind='box');


# ![boxplot.jpg](attachment:boxplot.jpg)
