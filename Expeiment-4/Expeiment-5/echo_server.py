import socket

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

host = '127.0.0.1'
port = 12345

try:
    server.bind((host, port))
    server.listen(1)

    print("Echo Server is waiting for connection...")

    conn, addr = server.accept()
    print("Connected by:", addr)

    with conn:
        while True:
            data = conn.recv(1024)
            if not data:
                break

            message = data.decode("utf-8")
            print("Client:", message)
            conn.sendall(data)

            if message.lower() == "exit":
                break

except OSError as error:
    print("Server Error:", error)

finally:
    server.close()
    print("Server closed.")
