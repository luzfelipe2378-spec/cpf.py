def aplicar_mascara_cpf(cpf):
    cpf = ''.join(filter(str.isdigit, cpf)) 
    
    if len(cpf) != 11:
        raise ValueError('CPF precisa ter 11 dígitos')
    
    return f'{cpf[0:3]}.{cpf[3:6]}.{cpf[6:9]}-{cpf[9:11]}'

print(aplicar_mascara_cpf(input('Digite seu CPF: ')))