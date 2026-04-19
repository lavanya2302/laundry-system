# 🧺 Mini Laundry Order Management System (Flask API)

## 📌 Project Description
A simple backend API built using Flask for a laundry/dry-cleaning store.  
The system allows managing customer orders, calculating billing, tracking order status, and generating dashboard analytics.

This project was built using an **AI-first development approach** with ChatGPT assistance for design, logic, and debugging.

---

## 🚀 Features

### 📦 Order Management
- Create new orders with customer details
- Add multiple garments (shirt, pants, saree)
- Automatic bill calculation based on quantity and price

### 📄 View Orders
- View all orders
- Filter orders by status
- Search by customer name or phone number

### 🔄 Order Status Tracking
Supported statuses:
- RECEIVED
- PROCESSING
- READY
- DELIVERED

### 📊 Dashboard
- Total number of orders
- Total revenue generated
- Orders grouped by status

---

## 🛠 Tech Stack
- Python
- Flask
- UUID (for unique order IDs)
- datetime module
- In-memory storage (Python list)

---

## ▶️ How to Run the Project

### 1. Install dependencies
```bash
pip install flask
