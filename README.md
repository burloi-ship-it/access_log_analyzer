<<<<<<< HEAD
# 🎓 Student Grade & Academic Report Manager

![Python](https://img.shields.io/badge/Python-3.8%2B-blue?style=for-the-badge&logo=python&logoColor=white)
![CLI](https://img.shields.io/badge/Interface-CLI-green?style=for-the-badge&logo=windows-terminal&logoColor=white)
![Storage](https://img.shields.io/badge/Storage-Pickle_Serialization-orange?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-Completed-brightgreen?style=for-the-badge)

A lightweight, persistent Command-Line Interface (CLI) application built in Python for managing student academic records, tracking grades across multiple disciplines, and automatically calculating promotion statuses.

---

## ✨ Key Features

* **➕ Add Student Grades:** Easily record new scores (1–10 scale) for any student and subject, automatically creating student profiles if they don't already exist.
* **🔍 View Recent Performance:** Query a specific student's history to inspect their last $N$ recorded grades (from 1 to 10 entries).
* **📊 Automated Academic Summary:** Generates a comprehensive report displaying each student's overall average score and determines their promotion status (`Promoted` if average > 5, otherwise `Not promoted`).
* **💾 Persistent Data Storage:** Utilizes Python's built-in `pickle` module to serialize and store records locally (`students.pkl`), ensuring data is preserved between sessions.
* **🛡️ Robust Input Validation:** Prevents crashes and data corruption through strict validation checks (e.g., alphabetical checks for names/disciplines, numeric range checks for grades, and safe file-loading exception handling).

---

## 🛠️ Technologies & Concepts Used

* **Language:** Python 3
* **Core Libraries:** `pickle` (data serialization), `os` (dynamic path resolution)
* **Data Structures:** Nested Dictionaries & Lists of Tuples (`{ "Student Name": [("Discipline", Score), ...] }`)
* **Programming Paradigms:** Procedural Programming, Defensive Programming (Input Sanitization & Exception Handling)

---

## 🚀 Getting Started

### Prerequisites
Make sure you have **Python 3.x** installed on your system.

### Installation & Execution

1. **Clone the repository:**
   ```bash
   git clone https://github.com/your-username/student-report-manager.git
   cd student-report-manager
   ```

2. **Run the application:**
   ```bash
   python main.py
   ```
   *(Note: Replace `main.py` with the actual name of your Python script).*

---

## 💻 Usage Example

Upon launching the script, you will be greeted by an interactive menu:

```text
------ STUDENTS REPORT---------

1. Add student score
2. See last students scores
3. See students score resume and promovation status
4. Exit program
Choose option (1-4): 1
Insert student name: John Doe
Insert student discipline: Mathematics
Insert student score: 9
You added student: John Doe | Discipline: Mathematics | Score: 9
```

---

## 🔮 Future Improvements

* [ ] Migrate storage from `pickle` to **SQLite** or **JSON** for human-readable exports and better scalability.
* [ ] Add functionality to **edit** or **delete** existing student records.
* [ ] Export final academic reports to **CSV** or **PDF** formats.
* [ ] Implement unit tests using `pytest`.

---

## 🤝 Contact & Portfolio

Created by **[Your Name]** – feel free to reach out or check out my other projects!

* **GitHub:** [@your-username](https://github.com/your-username)
* **LinkedIn:** [Your LinkedIn Profile](https://linkedin.com/in/your-profile)
=======
# access_log_analyzer
Simple access log analyzer
>>>>>>> cc705d2df1d521e078dafc1d8ff6bb9c4017e274
