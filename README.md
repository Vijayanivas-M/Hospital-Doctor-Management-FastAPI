# 🏥 Hospital Doctor Management System (FastAPI + MySQL)

A full-stack web application built with **FastAPI**, **MySQL** (`PyMySQL`), **Pydantic**, **Jinja2**, and custom responsive CSS to manage hospital doctor records, consultation fees, and availability status.

---

## ✨ Features

* **Doctor Registration (`/` & `POST /doctors`):** Register new doctors with client-side HTML5 validation and server-side **Pydantic** schema enforcement (experience $\ge 2$ years, consultation fee ₹300–₹2000).
* **Doctor Directory (`/view`):** View all registered doctors in a clean, responsive table rendered via **Jinja2** templates.
* **Controlled Profile Updates (`/details/{id}` & `POST /update/{id}`):** Edit a doctor's experience, consultation fee, and availability (`Available`, `Busy`, `On Leave`) while locking core identity fields (`name`, `specialization`, `email`) via `readonly` inputs and targeted SQL `UPDATE` queries.
* **Safe Record Deletion (`POST /delete/{id}`):** Delete doctor records with a browser confirmation prompt and Post/Redirect/Get (`303 See Other`) flow.
* **SQL Injection Protection:** All database operations use parameterized queries (`%s`) with `PyMySQL` `DictCursor`.

---

## 🛠️ Tech Stack

* **Backend Framework:** FastAPI + Uvicorn
* **Data Validation:** Pydantic (`BaseModel`, `Field`)
* **Templating & Frontend:** Jinja2, HTML5, Pure Responsive CSS (Medical Violet Theme)
* **Database:** MySQL + PyMySQL (`DictCursor`)

---

## 📂 Project Structure

```text
Hospital-Doctor-Management-FastAPI/
├── frontend/
│   ├── index.html      # Doctor registration form
│   ├── view.html       # Doctor directory table & actions
│   ├── edit.html       # Edit doctor profile form
│   └── styles.css      # Custom responsive CSS theme
├── main.py             # FastAPI routes & Jinja2 template rendering
├── database.py         # MySQL connection & parameterized CRUD queries
├── services.py         # Pydantic Doctor validation model
├── database.sql        # Database schema & sample seed records
└── README.md           # Project documentation
