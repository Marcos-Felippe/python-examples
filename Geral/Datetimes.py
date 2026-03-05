#!/usr/bin/env python
# coding: utf-8

# In[3]:


from datetime import datetime, timedelta
import zoneinfo


# In[30]:


# data
hoje = datetime.now()
print(hoje.date())
print(hoje.time())


# In[20]:


# variacoes de data
amanha = hoje + timedelta(days=1)
print(amanha.date())

proxima_semana = hoje + timedelta(weeks=1)
print(proxima_semana.date())


# In[21]:


data_contrato = datetime(year=2022, month=9, day=1)
atraso = hoje - data_contrato
print(atraso.days)


# In[22]:


# extrair datas em outros formatos
data_contrato = "01/09/2022"
data_contrato = datetime.strptime(data_contrato, "%d/%m/%Y")
print(data_contrato)


# In[25]:


# formato brasileiro
hoje = datetime.now()

print(hoje.strftime("%d/%m/%Y"))

print(hoje.strftime("%A"))
print(hoje.strftime("%B (%m)"))
print(hoje.strftime("%c"))
print(hoje.strftime("%I:%M:%S %p"))


# In[36]:


# fuso horario
# print(zoneinfo.available_timezones())
hoje = datetime.now()

zona = zoneinfo.ZoneInfo('America/New_York')
agora_NY = hoje.astimezone(zona)
print(agora_NY)

zona = zoneinfo.ZoneInfo('Brazil/East')
agora_BR = hoje.astimezone(zona)
print(agora_BR)


# In[ ]:




