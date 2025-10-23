from abc import ABC, abstractmethod


class ICommand(ABC):
    @abstractmethod
    def execute(self):
        pass

    @abstractmethod
    def undo(self):
        pass

# Устройства
class Light:
    def on(self):
        print("Свет включён")

    def off(self):
        print("Свет выключен")

class Door:
    def open(self):
        print("Дверь открыта")

    def close(self):
        print("Дверь закрыта")

class Thermostat:
    def __init__(self):
        self.temperature = 20

    def increase(self):
        self.temperature += 1
        print(f"Температура увеличена до {self.temperature}°C")

    def decrease(self):
        self.temperature -= 1
        print(f"Температура уменьшена до {self.temperature}°C")

# Команды
class LightOnCommand(ICommand):
    def __init__(self, light):
        self.light = light

    def execute(self):
        self.light.on()

    def undo(self):
        self.light.off()

class DoorOpenCommand(ICommand):
    def __init__(self, door):
        self.door = door

    def execute(self):
        self.door.open()

    def undo(self):
        self.door.close()

class TempUpCommand(ICommand):
    def __init__(self, thermostat):
        self.thermostat = thermostat

    def execute(self):
        self.thermostat.increase()

    def undo(self):
        self.thermostat.decrease()


class TV:
    def on(self):
        print(" Телевизор включён")

    def off(self):
        print(" Телевизор выключен")

class TVOnCommand(ICommand):
    def __init__(self, tv):
        self.tv = tv

    def execute(self):
        self.tv.on()

    def undo(self):
        self.tv.off()


class RemoteControl:
    def __init__(self):
        self.history = []

    def run_command(self, command):
        command.execute()
        self.history.append(command)

    def undo_last(self):
        if not self.history:
            print("Нет команд для отмены!")
        else:
            cmd = self.history.pop()
            cmd.undo()


if __name__ == "__main__":
    light = Light()
    door = Door()
    thermostat = Thermostat()
    tv = TV()

    remote = RemoteControl()

    remote.run_command(LightOnCommand(light))
    remote.run_command(DoorOpenCommand(door))
    remote.run_command(TempUpCommand(thermostat))
    remote.run_command(TVOnCommand(tv))

    print("\n Отмена последних двух команд:")
    remote.undo_last()
    remote.undo_last()
