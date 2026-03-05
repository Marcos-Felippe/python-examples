import phonenumbers
from phonenumbers import geocoder
from phonenumbers import carrier

# Arrumar o numero para tratamento
num = '+5521912345678'
numero_separado = phonenumbers.parse(num)
print(numero_separado)
# >>> Country Code: 55 National Number: 21912345678

# Verificar localização do numero
print(geocoder.description_for_number(numero_separado, 'pt-br'))

# Formatar um numero
numero_formatado = phonenumbers.parse('21912345678', 'BR')
print(phonenumbers.format_number(numero_formatado, phonenumbers.PhoneNumberFormat.NATIONAL)) # .INTERNATIONAL
# >>> (19) 99999-9999

# Verificar provedor
print(carrier.name_for_number(numero_formatado, 'pt-br'))

# Retirar um telefone de um texto
corpo_email = """
Prezados,

Este email tem como objetivo testar esta biblioteca.

Abs,
Escritor
(21)99999-9999"""

for telefone in phonenumbers.PhoneNumberMatcher(corpo_email, 'BR'):
    print(telefone)
