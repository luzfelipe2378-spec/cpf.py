from flask import Flask, request

app = Flask(__name__)

@app.route('/')
def homepage():
    return 'Bem-vindo. Use /cpf?cpf=00000000000 para formatar CPF.'

@app.route('/cpf', methods=['GET', 'POST'])
def cpf():
    
    numeros = request.values.get('cpf', '')
    
    
    numeros = ''.join(filter(str.isdigit, numeros))
    
    if len(numeros) != 11:
        return 'Erro: CPF precisa ter exatamente 11 dígitos', 400
    
    
    resultado = f'{numeros[0:3]}.{numeros[3:6]}.{numeros[6:9]}-{numeros[9:11]}'
    return resultado

if __name__ == '__main__':
    app.run(debug=True)
