# 💊 MEDICINE REMAINDER

## 📖 Project Description

This is a web application designed to help users manage their medication schedules and track important doctor's appointments. The project is built using the **Django** framework, providing a structured approach to data management and user interface rendering.

## ✨ Features

Based on the template and code files, the application is structured to handle:

* **Medicine Management:** Functions to add (`add_medicine.html`) and view (`medicine_list.html`) a list of required medications.
* **Appointment Tracking:** Capability to schedule (`add_appointment.html`) and list (`appointment_list.html`) appointments.
* **Timed Reminders:** Includes an audio file (`alarm.mp3`) suggesting an alarm or alert mechanism is used for reminders.
* **User Interface:** Web pages for base structure (`base.html`), user login (`login.html`), and various form-based interactions (`forms.py`).
* **Admin Access:** A dedicated Django admin interface for data management (`admin.py`).

## ⚙️ Technology Stack

| Component | Technology / File |
| :--- | :--- |
| **Backend Framework** | Django (Python) |
| **Primary Languages** | Python, HTML |
| **Database** | SQLite (`db.sqlite3`) |
| **Core Logic** | `models.py`, `views.py` |
| **User Interface** | HTML Templates |

## 🚀 Setup and Running the Project

The project is structured as a standard Django application.

### Prerequisites

* Python 3.x
* The Django package

### Installation Steps

1.  **Clone the Repository:**
    ```bash
    git clone [https://github.com/mahi7869/MEDICINE-REMAINDER.git](https://github.com/mahi7869/MEDICINE-REMAINDER.git)
    cd MEDICINE-REMAINDER
    ```

2.  **Install Dependencies:**
    *(Assuming Django is the core dependency)*
    ```bash
    pip install Django
    ```

3.  **Database Setup:**
    Apply the database schema from `models.py`:
    ```bash
    python manage.py makemigrations
    python manage.py migrate
    ```

4.  **Start the Server:**
    ```bash
    python manage.py runserver
    ```
    The application will typically run at `http://127.0.0.1:8000/`.
