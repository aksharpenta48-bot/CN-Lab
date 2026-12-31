
import socket

HOST = "127.0.0.1"
PORT = 12345

try:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client:
        client.connect((HOST, PORT))
        print("Connected to Echo Server")

        while True:
            message = input("Client: ")
            client.sendall(message.encode("utf-8"))

            if message.lower() == "exit":
                break

            reply = client.recv(1024)
            if not reply:
                print("Server disconnected.")
                break

            print("Server:", reply.decode("utf-8"))

        print("Disconnected from Server.")

except ConnectionRefusedError:
    print("Could not connect. Start echo_server.py first.")
except OSError as error:
    print("Client Error:", error)


 