# 20262014050024 – Damião Pedro Tomaz
# 20262014050020 – Daniel Bruno Azevedo Santos

def calcula_dv(digitos):
    soma = 0
    fator_inicial = len(digitos) + 1
    
    for digito in digitos:
        soma += int(digito) * fator_inicial
        fator_inicial -= 1

    resultado = soma % 11

    if resultado < 2:
        return "0"
    return str(11 - resultado)

def _valida_cpf(cpf):
    if not isinstance(cpf, str) or not cpf.isdigit() or len(cpf) != 11:
        raise ValueError("CPF inválido.")
    elif len(set(cpf)) == 1:
        raise ValueError("CPF inválido: todos os números são iguais.")
    dv1 = calcula_dv(cpf[:9])
    dez_digitos = cpf[:9] + dv1
    dv2 = calcula_dv(dez_digitos) 
    if dv1 != cpf[9] or dv2 != cpf[10]:
        raise ValueError("CPF inválido: dígito verificador incorreto.")
    return True