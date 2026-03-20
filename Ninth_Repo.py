# # 1st Question
class Car:
    def __init__(self, registration_number, maximum_speed):
        self.registration_number = registration_number
        self.maximum_speed = maximum_speed
        self.current_speed = 0
        self.travelled_distance = 0


if __name__ == "__main__":
    car = Car("ABC-123", 142)
    print("Registration number:", car.registration_number)
    print("Maximum speed:", car.maximum_speed, "km/h")
    print("Current speed:", car.current_speed, "km/h")
    print("Travelled distance:", car.travelled_distance, "km")

# 2nd Question
class Car:
    def __init__(self, registration_number, maximum_speed):
        self.registration_number = registration_number
        self.maximum_speed = maximum_speed
        self.current_speed = 0
        self.travelled_distance = 0

    def accelerate(self, change_of_speed):
        self.current_speed += change_of_speed

        if self.current_speed > self.maximum_speed:
            self.current_speed = self.maximum_speed

        if self.current_speed < 0:
            self.current_speed = 0

if __name__ == "__main__":
    car = Car("ABC-123", 142)

    car.accelerate(30)
    car.accelerate(70)
    car.accelerate(50)

    print("Current speed after accelerations:", car.current_speed, "km/h")

    car.accelerate(-200)

    print("Final speed after emergency brake:", car.current_speed, "km/h")

# 3rd question
class Car:
    def __init__(self, registration_number, maximum_speed):
        self.registration_number = registration_number
        self.maximum_speed = maximum_speed
        self.current_speed = 0
        self.travelled_distance = 0

    def accelerate(self, change_of_speed):
        self.current_speed += change_of_speed

        if self.current_speed > self.maximum_speed:
            self.current_speed = self.maximum_speed

        if self.current_speed < 0:
            self.current_speed = 0

    def drive(self, hours):
        # distance = speed × time
        self.travelled_distance += self.current_speed * hours

if __name__ == "__main__":
    car = Car("ABC-123", 142)

    car.accelerate(30)
    car.accelerate(70)
    car.accelerate(50)

    print("Current speed:", car.current_speed, "km/h")

    car.drive(1.5)
    print("Travelled distance:", car.travelled_distance, "km")

    car.accelerate(-200)
    print("Final speed:", car.current_speed, "km/h")

# 4th Question
import random

class Car:
    def __init__(self, registration_number, maximum_speed):
        self.registration_number = registration_number
        self.maximum_speed = maximum_speed
        self.current_speed = 0
        self.travelled_distance = 0

    def accelerate(self, change_of_speed):
        self.current_speed += change_of_speed

        if self.current_speed > self.maximum_speed:
            self.current_speed = self.maximum_speed

        if self.current_speed < 0:
            self.current_speed = 0

    def drive(self, hours):
        self.travelled_distance += self.current_speed * hours

if __name__ == "__main__":
    cars = []

    for i in range(1, 11):
        max_speed = random.randint(100, 200)
        car = Car(f"ABC-{i}", max_speed)
        cars.append(car)

    race_finished = False

    while not race_finished:
        for car in cars:
            speed_change = random.randint(-10, 15)
            car.accelerate(speed_change)

            car.drive(1)

            if car.travelled_distance >= 10000:
                race_finished = True

    print(f"{'Reg No':<10}{'Max Speed':<12}{'Current Speed':<15}{'Distance':<12}")
    print("-" * 50)

    for car in cars:
        print(f"{car.registration_number:<10}{car.maximum_speed:<12}{car.current_speed:<15}{car.travelled_distance:<12.2f}")



