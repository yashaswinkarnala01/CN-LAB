"""TCP Chat Client.

A receiver thread prints incoming messages while the main thread sends
what you type. Type 'quit' to leave. Usage: python chat_client.py [host] [port]
"""
import socket
import sys
import threading

HOST = sys.argv[1] if len(sys.argv) > 1 else "127.0.0.1"
PORT = int(sys.argv[2]) if len(sys.argv) > 2 else 6000


def receive(sock):
    while True:
        try:
            data = sock.recv(1024)
        except OSError:
            break
        if not data:
            print("\nDisconnected from server.")
            break
        print(data.decode(), end="", flush=True)


def main():
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.connect((HOST, PORT))
    threading.Thread(target=receive, args=(sock,), daemon=True).start()
    try:
        while True:
            msg = input()
            sock.sendall(msg.encode())
            if msg.strip().lower() == "quit":
                break
    except (EOFError, KeyboardInterrupt):
        pass
    finally:
        sock.close()


if __name__ == "__main__":
    main()
