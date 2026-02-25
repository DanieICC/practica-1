import socket
import threading

# Función para manejar la comunicación entre los diferentes clientes
def manejar_cliente(cliente, direccion):
    # Muestra la dirección del cliente
    print(f"\nConectado a: {direccion}")

    while True:
        # Recibe hasta 1024 bytes del cliente
        mensaje = cliente.recv(1024)

        # Mensaje está vacío || El cliente recibe la opción de salir
        if not mensaje or mensaje.decode() == "salir":
            print(f"Cliente [{direccion}] ha cerrado la conexión.")
            break
        
        # Muestra el mensaje recibido indicando qué cliente lo envío
        print(f"\n[{direccion}] envió: '{mensaje.decode()}'")

        mensajeD = mensaje.decode()
        partes = mensajeD.split()

        # Verificar que el split separe 3 elementos
        if len(partes) != 3:
            cliente.send("ERROR: Formato inválido. Use el formato correcto para hacer una operación.".encode())
            continue

        n1Str, op, n2Str = partes

        # Verificar que sean números y no símbolos o letras
        try:
            n1 = float(n1Str)
            n2 = float(n2Str)
        except ValueError:
            cliente.send("ERROR: Formato inválido. Ingrese números enteros o decimales para las operaciones.".encode())
            continue

        if op == "+":
            resultado = n1 + n2
        elif op == "-":
            resultado = n1 - n2
        elif op == "*" or op == "x":
            resultado = n1 * n2
            
        elif op == "/":
            if n2 != 0:
                resultado = n1 / n2
            else:
                resultado = None
                cliente.send("ERROR: No se puede dividir entre cero.".encode())

        else:
            resultado = None
            cliente.send("ERROR: Operador desconocido, use:  +, -, *, /".encode())
                
        if resultado != None:
            print(f"{n1} {op} {n2} = {resultado}")
            cliente.send(f"R = {resultado}".encode())

# Se crea el servidor
servidor = socket.socket(socket.AF_INET,socket.SOCK_STREAM)

# Se enlaza la ip y el puerto
servidor.bind(("127.0.0.1", 5000))

# Escuchando solicitudes de conexión
servidor.listen(5)

# Mensaje del lado del servidor
print("Servidor en espera de conexiones...")

# Bucle infinito para aceptar nuevos clientes
while True:
    cliente, direccion = servidor.accept()
    hilo = threading.Thread(target=manejar_cliente, args=(cliente, direccion))

    # Hilos Daemon, el hilo se cierra automáticamente si el programa principal termina.
    hilo.daemon = True
    # Inicio del hilo
    hilo.start()