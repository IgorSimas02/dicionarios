aluno = {
    'nome':'igor',
    'idade':'25',
    'curso':'engenharia de software'
}
print(aluno.get('nome'))

aluno['nota'] = '9.5'
print(aluno)
aluno.pop('idade')
print(aluno)

produtos = {"Arroz": 15.90, "Feijão": 9.50, "Macarrão": 4.20}
for chave,valor in produtos.items():
    print(chave,valor)

print(aluno.get('curso'))


turma = {

'aluno1' : {
    'aluno':'igor',
    'nota':'7'
},
'aluno2' : {
    'aluno':'andre',
    'nota':'7'
}
}
print(turma['aluno1']['aluno'],turma['aluno2']['nota'])

carro = {
    'marca': 'Toyota',
    'modelo': 'Corolla',
    'ano': 2020
}
carro['cor'] = 'preto'
print(carro)

notas = {
    'aluno1':{
        'nota':'7'
    },

    'aluno2':{
        'nota':'6'
    },

    'aluno3':{
        'nota': '9'
    }
}
print(notas['aluno1']['nota'])

notas.pop('aluno1')
print(notas)

produto = {
    "nome": "Arroz",
    "preco": 25.90,
    "estoque": 100
}