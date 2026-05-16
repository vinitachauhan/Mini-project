![alt text](image-1.png)

# Hospital Management System

Python Tkinter + MySQL based Hospital Management System.

---

# Install Dependency

```bash
pip install mysql-connector-python
```

---

# MySQL Setup

Open MySQL:

```bash
mysql -u root -p
```

Run these commands:

```sql
CREATE DATABASE Mydata;

USE Mydata;

CREATE TABLE hospital(
    Nameoftablets VARCHAR(255),
    ref VARCHAR(255),
    Dose VARCHAR(255),
    NumberofTablets VARCHAR(255),
    Lot VARCHAR(255),
    Issuedate VARCHAR(255),
    Expdate VARCHAR(255),
    DailyDose VARCHAR(255),
    StorageAdvice VARCHAR(255),
    NHSNumber VARCHAR(255),
    PatientName VARCHAR(255),
    DateOfBirth VARCHAR(255),
    PatientAddress VARCHAR(255)
);
```

---

# Configure Database

Inside `hospital.py`:

```python
password="YourMySQLPassword"
```

Example:

```python
password="root"
```

---

# Run Project

```bash
python hospital.py
```

---

# Features

- Add patient data
- Save data in MySQL
- View records in table
- Generate prescription
- Clear form
- Exit application

---

# Tech Used

- Python
- Tkinter
- MySQL
- mysql-connector-python