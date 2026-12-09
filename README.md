# Pharmacy Management System

## Project Overview

The Pharmacy Management System is a Python application designed to help manage medicine inventory, purchases, sales and pharmacy reports.

The application provides two interfaces:

- **Command-Line Interface (CLI)**
- **Graphical User Interface (GUI)** developed using Tkinter

The system uses JSON files to store and manage application data.

## Features

- **Medicine Inventory:** View available medicines and their details.
- **Purchase Medicine:** Add new medicines or increase the quantity of existing stock.
- **Sell Medicine:** Sell medicines and automatically update available stock.
- **Purchase Records:** Save purchase transaction details.
- **Sales Records:** Save sales transaction details.
- **Reports:** Display total purchase amounts, total sales amounts and transaction counts.
- **Input Validation:** Validate user input and prevent invalid quantities and prices.

## Technologies Used

- Python 3
- Tkinter
- JSON
- PyCharm
- Git and GitHub

## Project Structure

```text
Pharmacy-Management-System/
│
├── Pharmacy-Management-System/
│   ├── data/
│   │   ├── medicines.json
│   │   ├── purchases.json
│   │   └── sales.json
│   │
│   └── gui/
│       └── app.py
│
├── functions.py
├── day7_practice.py
├── day8_practice.py
├── README.md
└── .gitignore
```

*The structure above shows the main application files. Other practice files may also be included in the repository.*

## How to Run the Project

### Requirements

- Python 3.x
- PyCharm or another Python IDE

### Running the CLI Application

1. Open the project in PyCharm.
2. Open `day7_practice.py`.
3. Make sure the project root is the working directory.
4. Run the program.

### Running the GUI Application

1. Open the project in PyCharm.
2. Open `Pharmacy-Management-System/gui/app.py`.
3. Configure the working directory so the application can access the JSON data files.
4. Run the program.

## Data Storage

The application uses JSON files for data storage:

- `medicines.json` stores medicine inventory.
- `purchases.json` stores purchase transactions.
- `sales.json` stores sales transactions.

## Testing

The application was tested through different scenarios, including:

- Adding new medicines.
- Updating existing stock quantities.
- Selling medicines.
- Checking available stock.
- Recording purchase and sales transactions.
- Testing invalid quantities and prices.
- Checking purchase and sales reports.

## Project Purpose

This project was developed as part of a coursework assignment to practise Python programming, file handling, data management, input validation and graphical user interface development.

## GenAI Acknowledgement
ChatGPT (OpenAI) was used during development for programming guidance, explanations, debugging assistance and support with GitHub documentation.

The student is responsible for reviewing, testing and understanding the submitted work. The use of GenAI is acknowledged in accordance with the coursework requirements.

## Author

**Name:** Muhammad Muneeb

**Project:** Pharmacy Management System


