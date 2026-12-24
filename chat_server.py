"""TCP Chat Server (multi-client).

Every message from one client is broadcast to all the other clients.
Usage: python chat_server.py [port]
"""
import socket
import sys
import threading

HOST = "0.0.0.0"
PORT = int(sys.argv[1]) if len(sys.argv) > 1 else 6000

clients = {}                      # socket -> username
lock = threading.Lock()


def broadcast(message, sender=None):
    with lock:
        for sock in list(clients):
            if sock is not sender:
                try:
                    sock.sendall(message.encode())
                except OSError:
                    clients.pop(sock, None)


def handle_client(conn, addr):
    try:
        conn.sendall(b"Enter your name: ")
        name = conn.recv(1024).decode().strip() or f"{addr[0]}:{addr[1]}"
        with lock:
            clients[conn] = name
        print(f"[+] {name} joined from {addr}")
        broadcast(f"*** {name} joined the chat ***\n", conn)
        conn.sendall(b"Welcome! Type 'quit' to leave.\n")

        while True:
            data = conn.recv(1024)
            if not data or data.decode().strip().lower() == "quit":
                break
            text = data.decode().strip()
            print(f"{name}: {text}")
            broadcast(f"{name}: {text}\n", conn)
    except OSError:
        pass
    finally:
        with lock:
            name = clients.pop(conn, "someone")
        conn.close()
        print(f"[-] {name} left")
        broadcast(f"*** {name} left the chat ***\n")


def main():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:
        server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        server.bind((HOST, PORT))
        server.listen()
        print(f"Chat server listening on port {PORT} ...")
        while True:
            conn, addr = server.accept()
            threading.Thread(target=handle_client, args=(conn, addr), daemon=True).start()


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nServer stopped.")
