import os
import socket


class SocketChatServer:
    def __init__(self, path="/tmp/chat_socket"):
        self.path = path
        self.sock = None
        self.conn = None

    def setup(self):
        # Remove old socket file if exists
        if os.path.exists(self.path):
            os.remove(self.path)

        self.sock = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
        self.sock.bind(self.path)
        self.sock.listen(1)
        print("[Server] Waiting for client...")

    def start(self):
        self.setup()
        assert self.sock is not None
        self.conn, _ = self.sock.accept()
        print("[Server] Client connected.")

        while True:
            msg = input("You: ")
            self.send_message(msg)

            reply = self.receive_message()
            print("Them:", reply)

    def send_message(self, message: str):
        assert self.conn is not None
        self.conn.send(message.encode())

    def receive_message(self) -> str:
        assert self.conn is not None
        return self.conn.recv(1024).decode()

    def close(self):
        if self.conn:
            self.conn.close()
        if self.sock:
            self.sock.close()
        if os.path.exists(self.path):
            os.remove(self.path)


if __name__ == "__main__":
    try:
        chat = SocketChatServer()
        chat.start()
    except KeyboardInterrupt:
        print("\n[Server] Shutting down.")
        chat.close()
