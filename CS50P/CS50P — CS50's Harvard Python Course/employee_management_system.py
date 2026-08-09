class Employee:
    def __init__(self, name):
        self.name = name

    def __str__(self):
        return f"Employee: {name}"

    @classmethod
    def from_csv(cls, data_string):
        return Employee(data_string)

    def code(self):
        print(f"{self.name} is writing Python!")


class Developer(Employee):
    def __init__(self, name, salary):
        super().__init__(name)
        self.salary = salary

    @property
    def salary(self):
        return self._salary

    @salary.setter
    def salary(self, salary):
        if salary < 50000:
            raise ValueError(
                "We pay our Devs fairly! Salary must be at least 50.000.")
        else:
            self._salary = salary


def main():
    pass


if __name__ == "__main__":
    main()
