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

### 🖥️ Streamlit Display Elements

| Function | Description |
|---|---|
| `st.title()` | Displays a large title. |
| `st.header()` | Displays a section heading. |
| `st.write()` | Displays text, data, and other supported content. |
| `st.dataframe()` | Displays data in an interactive table. |
| `st.metric()` | Displays a key performance indicator with an optional change indicator. |
| `st.sidebar` | Creates a sidebar area for app content and controls. |
| `st.plotly_chart()` | Displays an interactive Plotly chart. |

### 🧩 Streamlit Widgets

| Category | Widget | Description |
|---|---|---|
| **Button** | `st.button()` | Displays a clickable button. |
| **Button** | `st.download_button()` | Provides a button to download a file or data. |
| **Button** | `st.form_submit_button()` | Submits the inputs inside a form. |
| **Button** | `st.link_button()` | Displays a button that opens a URL. |
| **Button** | `st.menu_button()` | Displays a menu button with selectable options. |
| **Button** | `st.page_link()` | Displays a link to another page in a multipage app. |
| **Selection** | `st.checkbox()` | Displays a checkbox for selecting or deselecting an option. |
| **Selection** | `st.color_picker()` | Allows the user to select a color. |
| **Selection** | `st.feedback()` | Displays a rating or feedback button group. |
| **Selection** | `st.multiselect()` | Allows the user to select multiple options from a list. |
| **Selection** | `st.pills()` | Displays selectable pill-shaped buttons. |
| **Selection** | `st.radio()` | Allows the user to select one option from a group. |
| **Selection** | `st.segmented_control()` | Displays a group of selectable segmented buttons. |
| **Selection** | `st.select_slider()` | Allows the user to select an option or range from a list. |
| **Selection** | `st.selectbox()` | Displays a dropdown list for selecting one option. |
| **Selection** | `st.toggle()` | Displays an on/off switch. |
| **Numeric Input** | `st.number_input()` | Accepts a numerical value. |
| **Numeric Input** | `st.slider()` | Allows the user to select a value using a slider. |
| **Date and Time** | `st.date_input()` | Allows the user to select a date. |
| **Date and Time** | `st.datetime_input()` | Allows the user to select a date and time. |
| **Date and Time** | `st.time_input()` | Allows the user to select a time. |
| **Text Input** | `st.text_input()` | Accepts a single line of text. |
| **Text Input** | `st.text_area()` | Accepts multiple lines of text. |
| **Text Input** | `st.chat_input()` | Provides a text input field for chat messages. |
| **Other** | `st.pagination()` | Displays pagination controls for navigating pages. |
| **Other** | `st.audio_input()` | Allows the user to record audio using a microphone. |
| **Other** | `st.data_editor()` | Displays data in an editable table. |
| **Other** | `st.file_uploader()` | Allows the user to upload files. |
| **Other** | `st.camera_input()` | Allows the user to capture an image using a camera. |

### ⚙️ How to Install and Use Streamlit

1. Create an app name with analysis=app via venv.
2. Create a `dashboard.py` file inside of app.
3. Create a `requirements.txt` file.
4. Write all external lib of python in `requirements.txt` file.
<div align="center">

### 🐍✨ Advanced Python • Learn • Practice • Build ✨🐍

</div>
