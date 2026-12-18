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

---

## 🧾 JSON (JavaScript Object Notation)

> 🔹 **JSON** stands for **JavaScript Object Notation**.
>
> 🔹 It is a lightweight data-interchange format used to store and exchange data.
>
> 🔹 JSON is commonly used in APIs and web applications to send and receive data.
>
> 🔹 JSON data is represented using key-value pairs and arrays.

### ⚙️ Working with JSON in Python

> 🐍 Python provides the built-in `json` module to work with JSON data.
>
> 🔹 Import the module using `import json`.
>
> 🔹 The `dump()` and `load()` methods are used when working with JSON files.
>
> 🔹 The `dumps()` and `loads()` methods are used when working with JSON strings.

### 📚 Common JSON Methods

| Method | Description |
|---|---|
| `json.dump()` | Writes Python data into a JSON file. |
| `json.load()` | Reads JSON data from a file and converts it into Python data. |
| `json.dumps()` | Converts Python data into a JSON-formatted string. |
| `json.loads()` | Converts a JSON-formatted string into Python data. |

### 💡 Example: Creating Python Data

```python
import json

students = {
    "id": 101,
    "Name": "Kavish",
    "Age": 20,
    "Salary": 120000,
    "Department": "CSE"
}

print(students)
```

**📤 Output**

```text
{'id': 101, 'Name': 'Kavish', 'Age': 20, 'Salary': 120000, 'Department': 'CSE'}
```

### 💾 Writing JSON Data to a File Using `dump()`

> 🔹 The `json.dump()` method writes Python data into a file in JSON format.
>
> 🔹 The `with` statement automatically closes the file after the operation.

**💡 Example**

```python
import json

students = {
    "id": 101,
    "Name": "Kavish",
    "Age": 20,
    "Department": "CSE"
}

with open("students.json", "w") as file:
    json.dump(students, file, indent=4)
```

**📄 Contents of students.json**

```json
{
    "id": 101,
    "Name": "Kavish",
    "Age": 20,
    "Department": "CSE"
}
```

> 💡 **Note:** The `indent=4` argument makes the JSON file easier to read by adding indentation.

### 📖 Reading JSON Data from a File Using `load()`

> 🔹 The `json.load()` method reads JSON data from a file and converts it into the corresponding Python object.

**💡 Example**

```python
import json

with open("students.json", "r") as file:
    data = json.load(file)

print(data)
print(data["Name"])
```

**📤 Output**

```text
{'id': 101, 'Name': 'Kavish', 'Age': 20, 'Department': 'CSE'}
Kavish
```

### 🔄 Converting Python Data and JSON Strings

> 🔹 Use `json.dumps()` to convert a Python object into a JSON string.
>
> 🔹 Use `json.loads()` to convert a JSON string back into a Python object.

**💡 Example**

```python
import json

student = {"name": "Kavish", "age": 20}

json_string = json.dumps(student)
print(json_string)

python_data = json.loads(json_string)
print(python_data)
print(python_data["name"])
```

**📤 Output**

```text
{"name": "Kavish", "age": 20}
{'name': 'Kavish', 'age': 20}
Kavish
```

> 💡 **Remember:**
>
> - `dump()` and `load()` work with files.
> - `dumps()` and `loads()` work with JSON strings.

---

## 🌐 Streamlit

> 🔹 **Streamlit** is an open-source Python framework used to create interactive web applications.
>
> 🔹 It is commonly used for data visualization, data analysis, and machine learning projects.
>
> 🔹 Streamlit provides ready-made components to display text, tables, charts, buttons, and other interactive elements.
>
> 🔹 It helps create dashboards and data applications using Python.

### ⚙️ Installing Streamlit

> 🔹 Streamlit can be installed using Python's package installer, `pip`.

**💡 Command**

```bash
python -m pip install streamlit
```

> 💡 **Note:** Run this command in the VS Code terminal or Command Prompt, not inside a Python file.

### 💻 Creating a Simple Streamlit Application

> 🔹 Create a Python file named **app.py**.
>
> 🔹 Import Streamlit using `import streamlit as st`.
>
> 🔹 Use Streamlit functions to add content and interactive elements to the application.

**💡 Example**

```python
import streamlit as st

st.title("My First Streamlit App")
st.write("Welcome to my application!")

name = st.text_input("Enter your name")

if st.button("Submit"):
    st.write("Hello", name)
```

### ▶️ Running a Streamlit Application

> 🔹 Open the terminal in the folder containing `app.py`.
>
> 🔹 Run the following command:

```bash
streamlit run app.py
```

> 🔹 Streamlit starts a local web server and opens the application in your browser.

### 🧰 Common Streamlit Functions

| Function | Description |
|---|---|
| `st.title()` | Displays a main title. |
| `st.header()` | Displays a section heading. |
| `st.subheader()` | Displays a smaller heading. |
| `st.write()` | Displays text and other supported data. |
| `st.text()` | Displays plain text. |
| `st.button()` | Creates a clickable button. |
| `st.text_input()` | Creates a text input field. |
| `st.number_input()` | Creates a number input field. |
| `st.checkbox()` | Creates a checkbox. |
| `st.selectbox()` | Creates a dropdown selection box. |
| `st.dataframe()` | Displays data in an interactive table. |
| `st.line_chart()` | Displays a line chart. |

> 💡 **Note:** Streamlit reruns the application script when a user interacts with a widget, such as clicking a button or changing an input.

<div align="center">

### 🐍✨ Advanced Python • Learn • Practice • Build ✨🐍

</div>
