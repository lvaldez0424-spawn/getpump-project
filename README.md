This project will power the GetPump backend.

## Setup

Follow these steps to run the project locally:

1. **Clone the repository:**
   ```bash
   git clone https://github.com/lvaldez0424-spawn/getpump-project.git
   cd getpump-project
   ```

2. **Create and activate a virtual environment:**
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables:**
   Copy `.env.example` to `.env` and update the values if needed:
   ```bash
   cp .env.example .env
   ```

5. **Run the Flask app:**
   ```bash
   python run.py
   ```
   The API will be available at `http://127.0.0.1:5000`.

## Environment variables

This project uses a `.env` file to load configuration settings at runtime without hard-coding sensitive values. Copy `.env.example` to `.env` and configure the following variables:

* `APP_CONFIG`: Chooses which configuration class the app loads (`development`, `testing`, or `production`). Defaults to `development` if not set.
* `DATABASE_URL`: Sets the database connection URI for SQLAlchemy. In development, if this is left unset, the app falls back to a local `sqlite:///dev.db` file.
* `JWT_SECRET`: Secret key loaded into the app configuration for future token signing (JWT authentication is not implemented yet).

## Migrations

There are no database models or migrations set up yet. Flask-Migrate is already initialized in the app factory, and migrations will be added once database models are created—for now, running the app in development defaults to a local `instance/dev.db` SQLite database.
