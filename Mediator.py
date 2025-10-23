from abc import ABC, abstractmethod

class IMediator(ABC):
    @abstractmethod
    def send_message(self, message, sender):
        pass

    @abstractmethod
    def add_user(self, user):
        pass

class ChatRoom(IMediator):
    def __init__(self):
        self.users = []

    def add_user(self, user):
        self.users.append(user)
        user.chatroom = self
        print(f" {user.name} присоединился к чату")

    def send_message(self, message, sender):
        if sender not in self.users:
            print(f" {sender.name} не в чате, сообщение не отправлено.")
            return

        for user in self.users:
            if user != sender:
                user.receive(message, sender)

class User:
    def __init__(self, name):
        self.name = name
        self.chatroom = None

    def send(self, message):
        if self.chatroom:
            print(f" {self.name}: {message}")
            self.chatroom.send_message(message, self)
        else:
            print(f" {self.name} не подключён к чату!")

    def receive(self, message, sender):
        print(f" {self.name} получил сообщение от {sender.name}: {message}")


if __name__ == "__main__":
    chat = ChatRoom()

    marat = User("Марат")
    aibol = User("Айбол")
    haizenberg = User("Хайзенберг")

    chat.add_user(marat)
    chat.add_user(aibol)
    chat.add_user(haizenberg)

    marat.send("Привет всем!")
    aibol.send("Привет, Алиса!")
    haizenberg.send("Как дела?")
