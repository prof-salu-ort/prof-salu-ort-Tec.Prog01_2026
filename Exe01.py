'''
Crie um programa em python de um formulário. 
O programa deve pedir para o usuário informar: 
   - Nome
   - E-mail
   - Idade
   - Peso
   - Altura

No final, imprima todos os dados inseridos pelo usuário na tela.
'''

#CAPTURANDO OS DADOS    

#Conversao de tipo (Type Casting)
#Por padrão o comando input captura o dado como string [str]

nome = input('Informe o seu nome: ') #string
email = str(input('Informe o seu e-mail: ')) #string
idade = int(input('Informe a sua idade: ')) #int
peso = float(input('Informe o seu peso: ')) #float
altura = float(input('Informe a sual altura: ')) #float

print(type(nome))
print(type(email))
print(type(idade))
print(type(peso))
print(type(altura))

#Exibindo os dados [concatenação]
print('Nome:', nome)
print('E-mail:', email)
print('Idade:', idade)
print('Peso:', peso)
print('Altura:', altura)