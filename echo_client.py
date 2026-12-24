"""TCP Echo Client.

Sends each line you type to the echo server and prints the reply.
Type 'quit' to exit. Usage: python echo_client.py [host] [port]
"""
import socket
import sys

HOST = sys.argv[1] if len(sys.argv) > 1 else "127.0.0.1"
PORT = int(sys.argv[2]) if len(sys.argv) > 2 else 5000


def main():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.connect((HOST, PORT))
        print(f"Connected to echo server {HOST}:{PORT}. Type 'quit' to exit.")
        while True:
            msg = input("You: ")
            if msg.lower() == "quit":
                break
            sock.sendall(msg.encode())
            reply = sock.recv(1024)
            if not reply:
                print("Server closed the connection.")
                break
            print("Echo:", reply.decode())


if __name__ == "__main__":
    main()
