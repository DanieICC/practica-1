import socket

cliente = socket.socket(socket.AF_INET,socket.SOCK_STREAM)

# Realizamos la conexión
cliente.connect(("127.0.0.1", 5000))

while True:

    # Enviar mensaje al servidor
    mensaje = input("\nEscriba dos números con un operador para hacer una operación. (Por ejemplo: '5 + 10'):\n\n")
    cliente.send(mensaje.encode())

    # Terminar la conexión
    if mensaje == "salir":
        print("Terminando la conexión...")
        break

    # Recibir respuesta del lado del servidor
    respuesta = cliente.recv(1024)
    print(respuesta.decode())

cliente.close()