import socket
import struct

sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

endereco = ('127.0.0.1',50000)
sock.connect(endereco)

while True:

    opcao = input('Você quer (c)reate, (r)ead, (u)pdate, (d)elete ou (s)air?')

    match opcao:
        case 'c':
            nome = input('Digite nome: ')
            carga = int(input('Digite carga: '))
            series = int(input('Digite numero de series: '))
            repeticoes = int(input('Digite numero de repeticoes: '))
            dificuldade = float(input('Digite dificuldade (0-10): '))
            nome_b = nome.encode()
            mensagem = opcao.encode()
            mensagem += len(nome_b).to_bytes(1,'big') + nome_b
            mensagem += carga.to_bytes(2,'big')
            mensagem += series.to_bytes(1,'little')
            mensagem += repeticoes.to_bytes(1,'big')
            mensagem +=  struct.pack('>d',dificuldade)
            sock.send(mensagem)

            id_b = sock.recv(2)
            id = int.from_bytes(id_b,'big',signed=True)
            if (id == -1):
                print('Erro de cadastro')
            else:
                print('Cadastrado com id', str(id))

        case 'r':
            id = int(input('Digite o id: '))
            mensagem = opcao.encode() + id.to_bytes(2,'big')
            sock.send(mensagem)

            tam = int.from_bytes(sock.recv(1),'big')
            nome = sock.recv(tam).decode()
            carga = int.from_bytes(sock.recv(2),'big')
            series = int.from_bytes(sock.recv(1),'little')
            repeticoes = int.from_bytes(sock.recv(1),'big')
            dificuldade = struct.unpack('>d',sock.recv(8))[0]

            print(nome, carga, series, repeticoes, dificuldade)


