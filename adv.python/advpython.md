<div align="center">

# 🐍🚀 Advanced Python

> **Advanced Python** focuses on powerful language features, professional programming techniques, and tools used to build efficient, scalable applications.

### 💻 Learn • Practice • Build

</div>

---

## 📁 File Handling

### 📖 What is File Handling?

File handling is the process of reading data from files and writing data to files.

It allows you to interact with files on a computer, enabling data to be stored and retrieved persistently.

File handling is useful for tasks such as storing login data and managing configuration files.

Python provides built-in functions and methods that make it easier to read, write, and create files.

### 🧰 Functions Used in File Handling

1. **`open()`**: open a file and return a file object.
2. **`read()`**: reads and returns the contents of a file.
3. **`write()`**: writes a string to a file.
4. **`close()`**: closes an open file.
5. **`with` statement**: manages a file context and automatically closes the file when the block ends.
6. **`seek()`**: move the file pointer to a specific position in the file.
7. **`tell()`**: return the current position of the file pointer.
8. **`flush()`**: forces buffered data to be written to the underlying file.
9. **`readline()`**: reads and returns one line from a file.
10. **`readlines()`**: reads all remaining lines and returns them as a list of strings.
11. **`writelines()`**: writes an iterable of strings to a file. It does not add newline characters automatically.
12. **`truncate()`**: resizes a file to a specified size.
13. **`os.remove()`**: deletes a file from the file system.
14. **`os.rename()`**: renames a file or directory.
15. **`os.path.dirname()`**: returns the directory portion of a path.

### 📂 File Handling Modes

Python provides different file modes for reading, writing, and appending data to files.

1. **`r`**: opens a file for reading. The file must already exist.
2. **`r+`**: opens an existing file for both reading and writing. It does not erase the existing contents.
3. **`w`**: opens a file for writing. It creates the file if it does not exist and erases existing contents if it does.
4. **`w+`**: opens a file for both reading and writing. It creates the file if needed and erases existing contents.
5. **`a`**: opens a file for appending. New data is added at the end; older data is not affected or deleted. The file is created if it does not exist.
6. **`a+`**: opens a file for both reading and appending. The file is created if it does not exist.

### 🧾 JSON

> 🔹 **JSON** stands for **JavaScript Object Notation**.
>
> 🔹 It is a document format.
>
> 🔹 It is used in API calls.
>
> 🔹 It represents data in a raw-data format.

### ⚙️ Methods

```python
import json

students = {
    "id": 101,
    "Name": "Kavish",
    "Age": 20,
    "Salary": 120000,
    "Department": "CSE"
}
```

> 🔹 `dump` is used to convert Object format into Json format.
>
> 🔹 `load` is used to load/read data of Json format.

---

## 🌐 Streamlit

> 🔹 Streamlit is a framework of python.
>
> 🔹 Streamlit provides own structure.
>
> 🔹 Streamlit is used to create a data visualization for data analysis.
>
> 🔹 Streamlit creates its own dashboard structure.
>
> 🔹 Streamlit provides data analysis just like grow app.
>
> 🔹 Streamlit provides GUI just like web app.
> 🔹 **Web host URL:** for phone; local host for web app in laptop/local.

### 📋 Streamlit Functions

| Function | Description |
|---|---|
| `st.title()` | Displays the main title of the app. |
| `st.header()` | Displays a section heading. |
| `st.write()` | Displays text, data, and other supported content. |
| `st.success()` | Displays a success message in a green message box. |
| `st.dataframe()` | Displays data in an interactive table. |
| `st.metric()` | Displays a key performance indicator with an optional change indicator. |
| `st.button()` | Displays a clickable button. |
| `st.selectbox()` | Displays a dropdown list for selecting one option. |
| `st.multiselect()` | Allows the user to select multiple options from a list. |
| `st.file_uploader()` | Allows the user to upload files. |
| `st.sidebar` | Creates a sidebar area for app content and controls. |
| `st.plotly_chart()` | Displays an interactive Plotly chart. |
| `st.download_button()` | Provides a button to download a file or data. |

### ⚙️ How to Install and Use Streamlit

1. Create an app name with analysis=app via venv.
2. Create a `dashboard.py` file inside of app.
3. Create a `requirements.txt` file.
4. Write all external lib of python in `requirements.txt` file.

### 🚀 How to Start Streamlit

```bash
python -m streamlit run app.py
```

---

## 🧩 OOPS

### 📖 What is OOPS in Python?

> 🔹 OOPS stands for Object Oriented Structure Language.
>
> 🔹 OOPS is object-oriented.
>
> 🔹 OOPS creates class and object.
>
> 🔹 OOPS provides security and data abstraction.
>
> 🔹 OOPS hides main data from users.
>
> 🔹 OOPS is used to provide structure.

### ⚙️ Features of OOPS

- Inheritance
- Encapsulation
- Polymorphism
- Abstraction

### 🏗️ What is a Class?

> 🔹 A class is a group of members and its member functions.
>
> 🔹 It is a **blueprint** of an object.

#### 📝 Syntax

```text
class ClassName:
    member function():
        statements

create an object of class
call the member function
```

#### 💻 Example — By Constructor

```python
class A:
    def __init__(self, name, age):
        self.name = name
        self.age = age

# Create an object
obj = A("Kavish", 20)
print("The details are:", obj.name, obj.age)
```

#### 💻 Example — Member Function

```python
class A:
    def details(name, age):
        print("My name is:", name)
        print("My age is", age)

obj = A()
A.details("Kavish", 20)
```

> 📝 **Note:** A constructor is the same name of class and made by class + constructor / `def __init__(self, variables)` and called by `self.variable`.

### 🎯 What is an Object?

> 🔹 An object is an instance of a class.
>
> 🔹 An object is an example of a class.
>
> 🔹 Class and object are correlated.

#### 💻 Example

```python
class A:
    def __init__(self, a, b):
        self.a = a
        self.b = b
        self.c = a * b

# Create an object
obj = A(10, 20)  # Here A() is an object of class A
print("Product is:", obj.c)
```

### 🧬 Inheritance

> 🔹 Inheritance is used to access parent class properties by a child class.

```text
A (Parent Class) ──────► B (Derived / Child Class)
```

#### 📋 Types of Inheritance

1. Single Inheritance
2. Multilevel Inheritance
3. Multiple Inheritance
4. Hierarchical Inheritance

##### 1. Single Inheritance

![B inherits from A.](images/single-inheritance.svg)

###### 💻 Example

```python
class Car:
    def __init__(self, brand, model, year):
        self.brand = brand
        self.model = model
        self.year = year


class Mechanic(Car):
    def __init__(self, brand, model, year, mechanicname):
        super().__init__(brand, model, year)
        self.mechanic = mechanicname


# Example usage:
service = Mechanic("Toyota", "Camry", 2022, "John")
print(service.brand, service.model, service.year, "- Mechanic:", service.mechanic)
```

**Output**

```text
Toyota Camry 2022 - Mechanic: John
```

> 📝 **Note:** Python uses the `super()` method to access parent class properties in its child class.

##### 2. Multilevel Inheritance

![B inherits from A, and C inherits from B.](images/multilevel-inheritance.svg)

###### 💻 Example

`ElectricCar` inherits from `Car`, which inherits from `Vehicle`.

```python
class Vehicle:
    def start(self):
        print("Vehicle started")


class Car(Vehicle):
    def drive(self):
        print("Car is moving")


class ElectricCar(Car):
    def charge(self):
        print("Battery is charging")


car = ElectricCar()
car.start()   # Inherited from Vehicle through Car
car.drive()   # Inherited from Car
car.charge()  # Defined in ElectricCar
```

**Output**

```text
Vehicle started
Car is moving
Battery is charging
```

##### 3. Multiple Inheritance

![C inherits from both A and B.](images/multiple-inheritance.svg)

###### 💻 Example

`AllInOne` uses `scan_page()` from `Scanner` and `print_page()` from `Printer`.

```python
class Printer:
    def print_page(self):
        print("Printing a page")


class Scanner:
    def scan_page(self):
        print("Scanning a page")


class AllInOne(Printer, Scanner):
    def copy_page(self):
        self.scan_page()
        self.print_page()


machine = AllInOne()
machine.copy_page()
```

**Output**

```text
Scanning a page
Printing a page
```

##### 4. Hierarchical Inheritance

![B and C both inherit directly from A.](images/hierarchical-inheritance.svg)

###### 💻 Example

`Car` and `Bike` both inherit `__init__()` directly from `Vehicle`.

```python
class Vehicle:
    def __init__(self, brand):
        self.brand = brand


class Car(Vehicle):
    def show(self):
        print(self.brand, "car")


class Bike(Vehicle):
    def show(self):
        print(self.brand, "bike")


car = Car("Toyota")
bike = Bike("Honda")
car.show()
bike.show()
```

**Output**

```text
Toyota car
Honda bike
```

---

## 🔀 Polymorphism

> 🔹 **Polymorphism** means different objects can respond to the same method call in their own way.
>
> 🔹 Think of asking each vehicle to describe itself. You call `show()` on both objects. The car prints `Toyota car`, and the bike prints `Honda bike`.

### 📋 Types of Polymorphism

#### 1. Compile-Time Polymorphism (Method Overloading)

**Method overloading** means giving several methods the same name but different inputs. In languages like Java, the compiler uses the inputs to choose which method to run.

> 🐍 **How Python handles this example**
>
> Python keeps only the last version if you define `carinfo()` twice in the same class. Here we use one method with an optional input instead.
>
> - `car.carinfo()` shows the car details.
> - `car.carinfo("John")` also shows the mechanic’s name.

##### 💻 Example

```python
class Car:
    def __init__(self, brand, model, year):
        self.brand = brand
        self.model = model
        self.year = year

    def carinfo(self, mechanicname=None):
        details = f"{self.brand} {self.model} {self.year}"
        if mechanicname is not None:
            details += f" - Mechanic: {mechanicname}"
        print(details)


car = Car("Toyota", "Camry", 2022)
car.carinfo()
car.carinfo("John")
```

**Output**

```text
Toyota Camry 2022
Toyota Camry 2022 - Mechanic: John
```

#### 2. Runtime Polymorphism (Method Overriding)

**Method overriding** means a child class gives its own version of a method it gets from its parent.

Here, `Vehicle` already has a `show()` method. When you call `show()` on a `Car` object, Python runs the version written inside `Car`.

##### 💻 Example

```python
class Vehicle:
    def __init__(self, brand):
        self.brand = brand

    def show(self):
        print(self.brand, "vehicle")


class Car(Vehicle):
    def show(self):
        print(self.brand, "car")


class Bike(Vehicle):
    def show(self):
        print(self.brand, "bike")


vehicles = [Vehicle("Ford"), Car("Toyota"), Bike("Honda")]
for vehicle in vehicles:
    vehicle.show()
```

**Output**

```text
Ford vehicle
Toyota car
Honda bike
```

> 🔹 The loop calls `vehicle.show()` each time. `Car` and `Bike` each override `Vehicle.show()`, so the output changes with the object.

## ENCAPSULATION
> It is a feature of OOPS  used to wrap data/method into a single unit called class.
> It restricts direct access to same object's components, which can prevent the accidental modification of the data.
> This is done by making the attributes private and providing public getter and settler methods to access the values
> Data visibility is done by access modifiers

### Types of Modifiers
1. Public modifier
2. Protected modifier
3. Private modifier

---

<div align="center">

### 🐍✨ Advanced Python • Learn • Practice • Build ✨🐍

</div>
