# 20262014050024 – Damião Pedro Tomaz
# 20262014050020 – Daniel Bruno Azevedo Santos

import ipaddress # Biblioteca padrão do Python para manipulação de endereços IP.
from ValidadorCpf import _valida_cpf # Importa a função de validação de CPF do arquivo ValidadorCpf.py.

ips = [] # Lista global que armazenará os IPs disponíveis e suas informações associadas (CPF e tempo de uso).
range_definido = False # Variável global que indica se o range de IPs foi definido. Inicialmente, é False, indicando que o range ainda não foi definido.

def _invalidar_ip(ip):
    if isinstance(ip, ipaddress.IPv4Address): # Se o IP já for uma instância de IPv4Address, retorna-o diretamente.
        return ip
    if not isinstance(ip, str): # Se o IP não for uma string, levanta um ValueError indicando que o IP é inválido.
        raise ValueError("IP inválido.")
    try: # Tenta criar uma instância de IPv4Address a partir da string fornecida.
        return ipaddress.IPv4Address(ip) 
    except ipaddress.AddressValueError: # AddressValueError é levantado se a string não representar um endereço IP válido.
        raise ValueError("IP inválido.")

def definir_range(ip_inicial, ip_final):
    global ips, range_definido # Declara que as variáveis ips e range_definido são globais, permitindo que sejam modificadas dentro da função.
    if range_definido:
        print("O range de IPs já foi definido.")
        return False
    inicio = _invalidar_ip(ip_inicial) # Converte o IP inicial para uma instância de IPv4Address usando a função _invalidar_ip.
    fim = _invalidar_ip(ip_final) # Converte o IP final para uma instância de IPv4Address usando a função _invalidar_ip.
    if fim < inicio: # Se o IP final for menor que o IP inicial, imprime uma mensagem de erro e retorna False, indicando que o range é inválido.
        print("IP final não pode ser menor que o inicial.")
        return False
    ips = []
    
    for endereco in range(int(inicio), int(fim) + 1): # Itera sobre o intervalo de endereços IP, convertendo cada endereço para um inteiro e criando uma instância de IPv4Address correspondente.
        ips.append({
            "ip": str(ipaddress.IPv4Address(endereco)), # Adiciona o endereço IP à lista ips como uma string.
            "cpf": "", # Inicializa o campo CPF como uma string vazia, indicando que o IP ainda não está associado a nenhum CPF.
            "tempo_uso": 3600, # Inicializa o tempo de uso como 3600 segundos (1 hora).
        })
    range_definido = True # Define a variável range_definido como True, indicando que o range de IPs foi definido com sucesso.
    return True

def _range_esta_definido(): # Função auxiliar que verifica se o range de IPs foi definido.
    if not range_definido:
        print("Defina o range de IPs antes de realizar esta operação.")
        return False
    return True

def obter_ip(cpf): # Função que recebe um CPF, valida-o e retorna um IP disponível associado a esse CPF, juntamente com o tempo de uso restante.
    if not _range_esta_definido():
        return None
    _valida_cpf(cpf) # Valida o CPF usando a função _valida_cpf importada do arquivo ValidadorCpf.py. Se o CPF for inválido, a função _valida_cpf levantará um ValueError.

    for ip_entrada in ips: # Itera sobre a lista de IPs disponíveis (ips) para verificar se o CPF já possui um IP associado.
        if ip_entrada['cpf'] == cpf:
            return ip_entrada['ip'], ip_entrada['tempo_uso']

    for ip in ips: # Itera novamente sobre a lista de IPs disponíveis (ips) para encontrar um IP que não esteja associado a nenhum CPF.
        if ip['cpf'] == '':
            ip['cpf'] = cpf
            ip['tempo_uso'] = 3600
            return ip['ip'], ip['tempo_uso']

    print("Não há IP disponível.")
    return None

def devolver_ip(cpf, ip):
    if not _range_esta_definido():
        return False
    _valida_cpf(cpf)

    ip = str(_invalidar_ip(ip)) # Converte o IP fornecido para uma instância de IPv4Address usando a função _invalidar_ip e, em seguida, converte-o para uma string.
    for ip_entrada in ips:
        if ip_entrada['ip'] == ip and ip_entrada['cpf'] == cpf: # Verifica se o IP fornecido está associado ao CPF fornecido.
            ip_entrada['cpf'] = '' # Se o IP estiver associado ao CPF, remove a associação definindo o campo 'cpf' como uma string vazia.
            ip_entrada['tempo_uso'] = 0 # Reseta o tempo de uso para 0 segundos.
            return True

    print("IP não encontrado ou não concedido a este CPF.")
    return False

def renovar_ip(cpf, ip) :
    if not _range_esta_definido():
        return False
    _valida_cpf(cpf)

    ip = str(_invalidar_ip(ip))
    for ip_entrada in ips:
        if ip_entrada['ip'] == ip and ip_entrada['cpf'] == cpf: # Verifica se o IP fornecido está associado ao CPF fornecido.
            ip_entrada['tempo_uso'] = 3600 # Se o IP estiver associado ao CPF, renova o tempo de uso definindo-o como 3600 segundos.
            return True

    print("IP não encontrado ou não concedido a este CPF.")
    return False

def fixar_ip(cpf, ip):
    if not _range_esta_definido():
        return False
    _valida_cpf(cpf)

    ip = str(_invalidar_ip(ip))
    for ip_entrada in ips: # Itera sobre a lista de IPs disponíveis (ips) para encontrar o IP fornecido.
        if ip_entrada['ip'] == ip:
            if ip_entrada['cpf'] == cpf: # Verifica se o IP fornecido já está associado ao CPF fornecido.
                return True
            if ip_entrada['cpf'] == '': # Se o IP não estiver associado a nenhum CPF, associa-o ao CPF fornecido e define o tempo de uso como 0 (fixo).
                ip_entrada['cpf'] = cpf # Associa o IP ao CPF fornecido.
                ip_entrada['tempo_uso'] = 0
                return True
            print("IP já está atribuído a outro CPF.")
            return False
    print("IP fora do range definido.")
    return False

def avancar_tempo(segundos):
    if not _range_esta_definido():
        return False
    
    if not isinstance(segundos, int) or segundos < 0: # Verifica se a quantidade de segundos fornecida é um número inteiro não negativo.
        print("A quantidade de segundos deve ser um inteiro não negativo.")
        return False
    for ip_entrada in ips:
        if ip_entrada['cpf'] != '' and ip_entrada['tempo_uso'] > 0: # Verifica se o IP está associado a um CPF e se o tempo de uso é maior que 0, evitando afetar ips fixos.
            ip_entrada['tempo_uso'] -= segundos # Subtrai a quantidade de segundos fornecida do tempo de uso restante do IP.
            if ip_entrada['tempo_uso'] <= 0: # Se o tempo de uso restante for menor ou igual a 0, remove a associação do IP com o CPF e reseta o tempo de uso para 0.
                ip_entrada['cpf'] = ''
                ip_entrada['tempo_uso'] = 0
    return True

def mostrar_alocacoes():
    if not _range_esta_definido():
        return
    
    quantidade_livres = 0
    for ip_entrada in ips:
        if ip_entrada['cpf'] != '':
            if ip_entrada['tempo_uso'] == 0:
                tempo_restante = "Fixo" # Se o tempo de uso for 0, significa que o IP está fixo, então a variável tempo_restante é definida como "Fixo".
            else:
                tempo_restante = f"{ip_entrada['tempo_uso']} segundos" 
            print(f"IP: {ip_entrada['ip']}, CPF: {ip_entrada['cpf']}, Tempo de uso restante: {tempo_restante}") # Exibe as informações do IP, CPF associado e tempo de uso restante.
        else:
            quantidade_livres += 1
    if quantidade_livres == len(ips):
        print("Não há alocações de IPs no momento.")
    print(f"Quantidade de IPs livres: {quantidade_livres}")


def _avancar_tempo_automatico(): # Função auxiliar que avança automaticamente o tempo em 60 segundos após cada operação, caso o range de IPs tenha sido definido.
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

        if escolha in {'2', '3', '4', '5', '6', '7'} and not _range_esta_definido(): # Verifica se o usuário escolheu uma opção que requer o range de IPs definido e se o range ainda não foi definido. Se o range não estiver definido, exibe uma mensagem de erro e continua para a próxima iteração do loop.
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
            cpf = ''.join(filter(str.isdigit, cpf)) # Remove todos os caracteres não numéricos do CPF, garantindo que apenas os dígitos permaneçam.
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

if __name__ == "__main__": # Verifica se o script está sendo executado diretamente e, nesse caso, chama a função main() para iniciar o programa.
    main()
