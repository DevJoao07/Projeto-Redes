from socket import *
import sys

server_socket = socket(AF_INET, SOCK_STREAM)

#Fill in start
porta = 6789
server_socket.bind(('', porta))
server_socket.listen(1)
#Fill in end

while True:
    print('Ready to serve...')
    conexao, addr = server_socket.accept()   #Fill in start / end

    try:
        requisicao = conexao.recv(1024).decode()      #Fill in start / end

        caminho = requisicao.split()[1]
        arquivo = caminho[1:]

        f = open(arquivo)
        conteudo = f.read()         #Fill in start / end

        #Fill in start
        conexao.send("HTTP/1.1 200 OK\r\n\r\n".encode())
        #Fill in end
        
        for c in conteudo:
            conexao.send(c.encode())
        
        conexao.send("\r\n".encode())
        conexao.close()

    except IOError:
        #Fill in start
        conexao.send("HTTP/1.1 404 Not Found\r\n\r\n".encode())
        conexao.send("<html><body><h1>404 Not Found</h1></body></html>".encode())
        #Fill in end
        
        #Fill in start
        conexao.close()
        #Fill in end

server_socket.close()
sys.exit()
