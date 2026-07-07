import socket
import struct
import banco

sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
endereco = ('127.0.0.1', 50000)

banco = banco.BD()

sock.bind(endereco)

sock.listen()

[dados, _] = sock.accept()

while True:

    opcode = dados.recv(1)
    if opcode is None:
            break
    
    opcode = opcode.decode()
    match opcode:
          
        case 'c':
            
            tam = int.from_bytes(dados.recv(1),'big')
            nome = dados.recv(tam).decode()
            carga = int.from_bytes(dados.recv(2),'big')
            series = int.from_bytes(dados.recv(1),'little')
            repeticoes = int.from_bytes(dados.recv(1),'big')
            dificuldade = struct.unpack('>d',dados.recv(8))[0]

            id = banco.inserir(nome, carga, series, repeticoes, dificuldade)
            if id is None:
                 id = -1

            mensagem = id.to_bytes(2,'big',signed=True)
            dados.send(mensagem)

        case 'r':
              
            id = int.from_bytes(dados.recv(2),'big')
            tupla = banco.buscar(id)
            nome = tupla[1]
            carga = tupla[2]
            series = tupla[3]
            repeticoes = tupla[4]
            dificuldade = tupla[5]

            nome_b = nome.encode()
            mensagem = len(nome_b).to_bytes(1,'big') + nome_b
            mensagem += carga.to_bytes(2,'big')
            mensagem += series.to_bytes(1,'little')
            mensagem += repeticoes.to_bytes(1,'big')
            mensagem +=  struct.pack('>d',dificuldade)

            dados.send(mensagem)