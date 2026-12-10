# 20262014050024 – Damião Pedro Tomaz
# 20262014050020 – Daniel Bruno Azevedo Santos

import ipaddress

ips = []
range_definido = False

def _invalidar_ip(ip):
    # Valida internamente um endereço IPv4 e lança ValueError se for inválido.
    if isinstance(ip, ipaddress.IPv4Address):
        return ip
    if not isinstance(ip, str):
        raise ValueError("IP inválido.")
    try:
        return ipaddress.IPv4Address(ip)
    except (ipaddress.AddressValueError, TypeError) as erro:
        raise ValueError("IP inválido.") from erro

def definir_range(ip_inicial, ip_final):
    # Define o pool uma única vez, antes de qualquer operação de alocação.
    global ips, range_definido
    if range_definido:
        print("O range de IPs já foi definido.")
        return False
    inicio = _invalidar_ip(ip_inicial)
    fim = _invalidar_ip(ip_final)
    if fim < inicio:
        print("IP final não pode ser menor que o inicial.")
        return False
    ips = []
    
    for endereco in range(int(inicio), int(fim) + 1):
        ips.append({
            "ip": str(ipaddress.IPv4Address(endereco)),
            "cpf": "",
            "tempo_uso": 3600,
        })
    range_definido = True
    return True

def _range_esta_definido():
    if not range_definido:
        print("Defina o range de IPs antes de realizar esta operação.")
        return False
    return True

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

def obter_ip(cpf):
    #recebe um CPF, que deve ser validado (dois dígitos verificadores). 
#Se o CPF for válido e houver IP disponível, retorna o IP e o tempo de uso em 
#segundos (3600). Se não houver IP disponível, retorna None.
    if not _range_esta_definido():
        return None

    _valida_cpf(cpf)

    # Reaproveita a concessão ativa ou o IP reservado para esse CPF.
    for ip_entrada in ips:
        if ip_entrada['cpf'] == cpf:
            return ip_entrada['ip'], ip_entrada['tempo_uso']

    for ip in ips:
        if ip['cpf'] == '':
            ip['cpf'] = cpf
            ip['tempo_uso'] = 3600
            return ip['ip'], ip['tempo_uso']

    print("Não há IP disponível.")
    return None

def devolver_ip(cpf, ip):
    #recebe o IP e o CPF. Libera o IP se ele estiver concedido a esse 
#CPF, e retorna True ou False.
    if not _range_esta_definido():
        return False
    _valida_cpf(cpf)
    ip = str(_invalidar_ip(ip))
    for ip_entrada in ips:
        if ip_entrada['ip'] == ip and ip_entrada['cpf'] == cpf:
            ip_entrada['cpf'] = ''
            ip_entrada['tempo_uso'] = 3600
            return True

    print("IP não encontrado ou não concedido a este CPF.")
    return False

def renovar_ip(cpf, ip) :
    # recebe  o  IP  e  o  CPF,  valida-os  e  reseta  o  tempo  de  uso  para 3600
    if not _range_esta_definido():
        return False
    _valida_cpf(cpf)
    ip = str(_invalidar_ip(ip))
    for ip_entrada in ips:
        if ip_entrada['ip'] == ip and ip_entrada['cpf'] == cpf:
            ip_entrada['tempo_uso'] = 3600
            return True

    print("IP não encontrado ou não concedido a este CPF.")
    return False

def fixar_ip(cpf, ip):
    #deixa  o  IP  reservado  para  um  determinado  CPF,  marca  o  tempo remanescente com zero se ainda não foi atribuído.
    if not _range_esta_definido():
        return False
    _valida_cpf(cpf)
    ip = str(_invalidar_ip(ip))
    for ip_entrada in ips:
        if ip_entrada['ip'] == ip:
            if ip_entrada['cpf'] == cpf:
                return True
            if ip_entrada['cpf'] == '':
                ip_entrada['cpf'] = cpf
                ip_entrada['tempo_uso'] = 0
                return True
            else:
                print("IP já está atribuído a outro CPF.")
                return False
    print("IP fora do range definido.")
    return False

def avancar_tempo(segundos):
    #recebe uma quantidade de segundos e invalida os IPs cujo tempo de uso venceu, devolvendo-os ao pool. 
    if not _range_esta_definido():
        return False
    if not isinstance(segundos, int) or segundos < 0:
        print("A quantidade de segundos deve ser um inteiro não negativo.")
        return False
    for ip_entrada in ips:
        if ip_entrada['cpf'] != '' and ip_entrada['tempo_uso'] > 0:
            ip_entrada['tempo_uso'] -= segundos
            if ip_entrada['tempo_uso'] <= 0:
                ip_entrada['cpf'] = ''
                ip_entrada['tempo_uso'] = 0
    return True

def mostrar_alocacoes():
    #mostra todos os IPs, apenas se houver CPF a que estão atribuídos e o tempo remanescente de uso
    if not _range_esta_definido():
        return
    quantidade_livres = 0
    for ip_entrada in ips:
        if ip_entrada['cpf'] != '':
            if ip_entrada['tempo_uso'] == 0:
                tempo_restante = "Fixo"
            else:
                tempo_restante = f"{ip_entrada['tempo_uso']} segundos"
            print(f"IP: {ip_entrada['ip']}, CPF: {ip_entrada['cpf']}, Tempo de uso restante: {tempo_restante}")
        else:
            quantidade_livres += 1
    if quantidade_livres == len(ips):
        print("Não há alocações de IPs no momento.")
    print(f"Quantidade de IPs livres: {quantidade_livres}")


def _avancar_tempo_automatico():
    if range_definido:
        avancar_tempo(60)

def main():
    while True:
        print("\nMenu:")
        print("1. Definir range de IPs")
        print("2. Obter IP")
        print("3. Devolver IP")
        print("4. Renovar IP")
        print("5. Fixar IP")
        print("6. Avançar tempo")
        print("7. Mostrar alocações")
        print("8. Sair\n")

        escolha = input("Escolha uma opção: ")

        if escolha in {'2', '3', '4', '5', '6', '7'} and not _range_esta_definido():
            continue
        if escolha == '1' and range_definido:
            print("O range de IPs já foi definido.")
            continue

        if escolha == '1':
            ip_inicial = input("Digite o IP inicial: ")
            try:
                ip_inicial = _invalidar_ip(ip_inicial)
            except ValueError as erro:
                print(erro)
                continue
            ip_final = input("Digite o IP final: ")
            try:
                ip_final = _invalidar_ip(ip_final)
            except ValueError as erro:
                print(erro)
                continue
            try:
                if definir_range(ip_inicial, ip_final):
                    print("Range de IPs definido com sucesso.")
            except ValueError as erro:
                print(erro)
            _avancar_tempo_automatico()
        elif escolha == '2':
            cpf = input("Digite o CPF: ")
            cpf = ''.join(filter(str.isdigit, cpf))
            try:
                resultado = obter_ip(cpf)
                if resultado:
                    ip, tempo_uso = resultado
                    print(f"IP obtido: {ip}, Tempo de uso: {tempo_uso} segundos")
            except ValueError as erro:
                print(erro)
            _avancar_tempo_automatico()
        elif escolha == '3':
            cpf = input("Digite o CPF: ")
            cpf = ''.join(filter(str.isdigit, cpf))
            try:
                _valida_cpf(cpf)
            except ValueError as erro:
                print(erro)
                _avancar_tempo_automatico()
                continue
            ip = input("Digite o IP a ser devolvido: ")
            try:
                ip = _invalidar_ip(ip)
            except ValueError as erro:
                print(erro)
                _avancar_tempo_automatico()
                continue
            try:
                if devolver_ip(cpf, ip):
                    print("IP devolvido com sucesso.")
            except ValueError as erro:
                print(erro)
            _avancar_tempo_automatico()
        elif escolha == '4':
            cpf = input("Digite o CPF: ")
            cpf = ''.join(filter(str.isdigit, cpf))
            try:
                _valida_cpf(cpf)
            except ValueError as erro:
                print(erro)
                _avancar_tempo_automatico()
                continue
            ip = input("Digite o IP a ser renovado: ")
            try:
                ip = _invalidar_ip(ip)
            except ValueError as erro:
                print(erro)
                _avancar_tempo_automatico()
                continue
            try:
                if renovar_ip(cpf, ip):
                    print("IP renovado com sucesso.")
            except ValueError as erro:
                print(erro)
            _avancar_tempo_automatico()
        elif escolha == '5':
            cpf = input("Digite o CPF: ")
            cpf = ''.join(filter(str.isdigit, cpf))
            try:
                _valida_cpf(cpf)
            except ValueError as erro:
                print(erro)
                _avancar_tempo_automatico()
                continue
            ip = input("Digite o IP a ser fixado: ")
            try:
                ip = _invalidar_ip(ip)
            except ValueError as erro:
                print(erro)
                _avancar_tempo_automatico()
                continue
            try:
                if fixar_ip(cpf, ip):
                    print("IP fixado com sucesso.")
            except ValueError as erro:
                print(erro)
            _avancar_tempo_automatico()
        elif escolha == '6':
            try:
                segundos = int(input("Digite a quantidade de segundos para avançar: "))
                if avancar_tempo(segundos):
                    print(f"Tempo avançado em {segundos} segundos.")
            except ValueError:
                print("Digite um número inteiro válido de segundos.")
        elif escolha == '7':
            mostrar_alocacoes()
            _avancar_tempo_automatico()
        elif escolha == '8':
            break
        else:
            print("Opção inválida.")

if __name__ == "__main__":
    main()
