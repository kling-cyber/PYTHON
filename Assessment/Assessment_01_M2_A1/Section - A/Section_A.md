# 🐍 Assessment 1 (M2-A1) – Python for Data Science

## Section A – Concept Application

---

### S1. Data Science Lifecycle and Generative AI

The main goal of the food delivery company is to predict which restaurant zones will receive the most orders between 7 PM and 9 PM. I would approach this problem in the following stages:

1. **Problem Definition:** Decide exactly what needs to be predicted and how success will be measured. This produces a clear problem statement and success criteria.
2. **Data Collection:** Collect the last two years of order records, including order times, restaurant zones and dates. This produces the raw dataset.
3. **Data Preparation:** Remove duplicate orders, handle missing values and correct inconsistent dates and zone names. This produces a clean dataset.
4. **Exploration:** Compare order counts across zones, weekdays and peak hours using charts and summaries. This produces an exploratory analysis report.
5. **Modelling:** Use historical order patterns to train a model that predicts evening demand for each zone. This produces a trained prediction model.
6. **Evaluation:** Test the model on more recent historical orders that were not used for training and compare predicted and actual demand using a measure such as Mean Absolute Error. This produces a performance report.

Generative AI could help during data preparation by suggesting Python code for cleaning the spreadsheets. However, the code needs to be checked because it might accidentally remove genuine orders.

AI could also help during exploration by suggesting charts and ways to compare different zones. Its suggestions must be verified because it may describe patterns that are not actually supported by the data.

---

### S2. Git Branching Strategy

If all three developers work directly on the main branch, an unfinished change made by one person can affect everyone else's work. I would give each developer a separate feature branch so that they can work independently.

For example, the branches could be `feature/data-cleaning`, `feature/reporting` and `feature/order-tracking`. Each developer would follow the same commands with their own branch name.

```bash
git switch main
git pull origin main
git switch -c feature/order-tracking

git add .
git commit -m "Add order tracking functionality"
git push -u origin feature/order-tracking
```

After pushing, the developer opens a Pull Request on GitHub with main as the target branch. The other developers review and test the changes before approving and merging the request. Direct pushes to main should be restricted.

A conflict could happen if two developers change the same setting in a shared configuration file. The developer can bring the latest main changes into their feature branch using:

```bash
git fetch origin
git merge origin/main
```

They would then open the conflicting file, discuss which changes are needed, remove the conflict markers and test the combined code.

```bash
git add .
git commit -m "Resolve configuration conflict"
git push
```

After the reviewed Pull Request is merged, each developer can update their local main branch:

```bash
git switch main
git pull origin main
```

This keeps main stable without forcing the developers to wait for one another.

---

### S3. Functional Programming

Instead of calculating the commission separately for every order, I would create a function called `calculate_commission()`. If the commission rate changes later, only this function needs to be updated.

The `map()` function can apply the same calculation to every order using a lambda. It is convenient here because every record needs the same transformation. A normal for loop would also work, but map avoids manually building the result list.

For an audit, `filter()` can select only those order records whose commission is above a given amount. Finally, `reduce()` can add all the commissions together to calculate the total payout in one expression.

For example, assuming a 15% commission and an audit threshold of Rs 50:

```python
from functools import reduce

orders = [
    {"id": 1, "amount": 150},
    {"id": 2, "amount": 250},
    {"id": 3, "amount": 400},
    {"id": 4, "amount": 600},
    {"id": 5, "amount": 800}
]

def calculate_commission(amount):
    return amount * 0.15

records = list(map(
    lambda order: {**order, "commission": calculate_commission(order["amount"])},
    orders
))

audit = list(filter(lambda order: order["commission"] > 50, records))
total = reduce(lambda acc, order: acc + order["commission"], records, 0)

print("Audit records:", audit)
print("Total commission:", total)
```

Expected total commission: Rs 330.0. The audit contains orders 3, 4 and 5. Keeping the order IDs also makes it easier for the finance team to identify the original transactions.

---

### S4. Inheritance and Method Overriding

In a food delivery application, customers, delivery partners and admins are all users, but their profile details are different. Rather than writing the common code three times, I would create a base class called User containing shared information such as name and user ID.

The three subclasses can inherit these common attributes and override display_profile() to show their own profile information. Python will call the appropriate method depending on the actual object in the list.

If display_profile() is missing from both the base class and a particular subclass, calling it on that object raises an AttributeError. This can stop the loop before the remaining profiles are displayed.

To avoid this, I would provide a default display_profile() method in the base class. A new subclass can then inherit that method even if it does not provide its own version.

```python
class User:
    def __init__(self, name):
        self.name = name

    def display_profile(self):
        print("User:", self.name)

class Customer(User):
    def display_profile(self):
        print("Customer:", self.name)

class DeliveryPartner(User):
    def display_profile(self):
        print("Delivery Partner:", self.name)

class Admin(User):
    def display_profile(self):
        print("Admin:", self.name)

users = [Customer("Rahul"), DeliveryPartner("Amit"), Admin("Priya")]

for user in users:
    user.display_profile()
```

This is an example of polymorphism. The same method call works for different user types, and the default method prevents missing-method errors for future subclasses that follow this design.

---

### S5. API Status Codes and Exception Handling

While working with a payment gateway, I would first check the status code instead of assuming that every request was successful.

| Status code | Meaning | Action |
| --- | --- | --- |
| 200 | OK | Process the response and save the validated result. |
| 401 | Unauthorized | Check or refresh the authentication credentials before retrying. |
| 429 | Too Many Requests | Wait according to the Retry-After header, if available, and retry with a limit. |
| 500 | Internal Server Error | Report the failure and avoid saving incomplete data. Retry only when safe. |

The try block contains the file operations that might fail, while except handles errors and displays a useful message instead of letting the program crash.

The finally block runs when execution leaves the try-except structure, even if an exception was raised. It is useful for closing resources and cleaning up temporary files.

However, simply closing a file does not undo a partially completed write. I would first write the validated response to a temporary file and replace the original file only after the write succeeds. If an exception occurs, the original file remains unchanged and finally can remove the temporary file.

For payment requests, I would also avoid blindly retrying a failed transaction, since the payment might already have been processed.

---

### S6. Regular Expressions

Customer phone numbers may contain unnecessary spaces, incorrect digits or different formatting. I would use Python's re module to identify entries that follow the required format.

Assuming the company accepts Indian mobile numbers, the pattern should start with a digit from 6 to 9, followed by nine more digits. It should also check the boundaries of the number so that a valid-looking part of a longer invalid number is not extracted.

The re.findall() function is useful because it returns every matching entry from the text. In comparison, re.search() only finds the first match, which would not be enough when cleaning a whole customer list.

```python
import re

data = """
9876543210
1234567890
8765432109
98765
7654321098
"""

pattern = r"(?m)^[ \t]*([6-9][0-9]{9})[ \t]*$"
valid_numbers = re.findall(pattern, data)

print(valid_numbers)
```

Expected output:

```text
['9876543210', '8765432109', '7654321098']
```

One practical problem is that a genuine number may be entered as +91 98765 43210. A strict ten-digit pattern would reject it even though the number is valid. I would normalize accepted country codes and separators before validating each entry. For individual records, re.fullmatch() can also be used to check the entire normalized number.

A regular expression checks the format of a number, but it cannot confirm whether that number is active or belongs to a particular customer.
