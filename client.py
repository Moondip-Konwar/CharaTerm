import socket


class SocketChatClient:
    def __init__(self, path="/tmp/chat_socket"):
        self.path = path
        self.sock = None

    def connect(self):
        self.sock = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
        print("[Client] Connecting...")
        self.sock.connect(self.path)
        print("[Client] Connected to server.")

    def start(self):
        self.connect()

        while True:
            # incoming = self.receive_message()
            # print("Them:", incoming)

            msg = input("You: ")
            self.send_message(msg)

    def send_message(self, message: str):
        assert self.sock is not None
        self.sock.send(message.encode())

    def receive_message(self) -> str:
        assert self.sock is not None
        return self.sock.recv(1024).decode()

    def close(self):
        if self.sock:
            self.sock.close()


if __name__ == "__main__":
    try:
        chat = SocketChatClient()
        chat.start()
    except KeyboardInterrupt:
        print("\n[Client] Closing connection.")
        chat.close()
