#variaveis.py

#Regras de nomenclatura de variaveis
# Devem começar com uma letra ou sublinhado (_).
# Não podem começar com um número.
# Podem conter apenas letras, números e sublinhados.
# Diferenciam maiúsculas de minúsculas (idade é diferente de Idade).[case sensitive]

nome01 = 'Juca'
idade = 23
email = 'ana@gmail.com'
tel = '987654312'
nome_completo = 'Carlos Amaral Dutra'

#[case sensitive]
curso = 'TI'
CURSO = 'Marketing'

#Tipos de dados
#string (str) [caractere] sempre entre aspas simples ou duplas
disciplina = 'Téc. Programação I'
#int [inteiros]
temperarura = 32
#float [reais] casa decimal representada por '.' 
salario = 3500.56
#boolean [logico] (True | False)
tem_cnh = True

#O Comando type exibe o tipo de dado de uma variavel
print(type(disciplina))
print(type(temperarura))
print(type(salario))
print(type(tem_cnh))
#Tipagem dinamica
tem_cnh = 1234
print(type(tem_cnh))