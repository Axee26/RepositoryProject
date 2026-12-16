# Your First Clean Repository

## Project Overview

This project demonstrates the basic structure and best practices of a clean Python repository. It uses a virtual environment, manages dependencies with `requirements.txt`, and handles configuration variables securely using `python-dotenv`.

The goal is to create a project that anyone can clone, configure, and run locally.

## Project Structure

```text
your-first-clean-repository/
│
├── .env.example
├── .gitignore
├── main.py
├── README.md
└── requirements.txt
```

## Requirements

- Python 3.8 or higher
- Git
- pip

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/YOUR_REPOSITORY.git
cd YOUR_REPOSITORY
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the virtual environment

**Windows:**
```bash
.venv\Scripts\activate
```

**macOS / Linux:**
```bash
source .venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

## Configuration

This project uses environment variables to keep configuration separate from the source code.

Create your local `.env` file by copying the example:

**Windows:**
```bash
copy .env.example .env
```

**macOS / Linux:**
```bash
cp .env.example .env
```

Open the `.env` file and configure the variables:

| Variable | Description |
|---|---|
| `APP_NAME` | The name of the application. |
| `API_KEY` | A secret key used for configuration. |

**Important:** Never commit your `.env` file or share your actual API keys. The `.env` file is excluded from Git through `.gitignore`.

## Usage

Once the installation and configuration are complete, run the application:

```bash
python main.py
```

The program will:
- Load the configuration from the `.env` file.
- Display the application name.
- Check whether the API key is available without displaying its actual value.
- Display a clear error message if a required environment variable is missing.

### Expected Output

```text
Application: My Python App
API_KEY loaded: True
```

*The output may vary depending on your `.env` configuration.*

## Project Hygiene

This repository follows basic Python project best practices:

- `.venv/` is excluded from version control.
- `__pycache__/` and generated files are ignored.
- `.env` is excluded to protect sensitive information.
- `.env.example` documents the required environment variables.
- `requirements.txt` lists the project dependencies.
- Git is used to track changes through meaningful commits.

## Author

Created as part of the **Data Science: Environment & Database** course.

