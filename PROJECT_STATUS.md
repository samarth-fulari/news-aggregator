# Project Status

## Current Milestone

**Milestone 1 - Fetch News from GNews API**

## Completed

### Application

- Project created.
- Connected to the GNews API.
- Successfully fetched top headlines.
- Parsed JSON responses.
- Displayed article details in the terminal.
- Added exception handling for network errors.
- Added HTTP status code validation.
- Refactored the application into a `main()` function.
- Separated configuration from application logic.
- Moved the API key out of the main application code.
- Added `config.example.py` as a configuration template.
- Added user-friendly handling for unsuccessful API requests.

### Documentation

- Created `README.md`.
- Created `LEARNING.md`.
- Created `PROJECT_STATUS.md`.
- Created `CHANGELOG.md`.
- Created `journal.md`.

### Git & GitHub

- Initialized a Git repository.
- Learned tracked and untracked files.
- Learned the Git staging area.
- Added a `.gitignore` file.
- Excluded `__pycache__/` and `.pyc` files.
- Excluded the local `config.py` containing the API key.
- Created meaningful Git commits.
- Learned how to restore changes using Git.
- Created a GitHub repository.
- Connected the local repository to GitHub.
- Pushed the project and commit history to GitHub.

## Current Features

- Fetches top headlines from the GNews API.
- Displays:
  - Title
  - Description
  - Published Date & Time
  - URL
- Handles network-related exceptions.
- Handles unsuccessful HTTP responses.
- Keeps the API key outside the tracked source code.

## Current Project Structure

```text
News-Aggregator/
├── main.py
├── helper.py
├── config.py
├── config.example.py
├── .gitignore
├── README.md
├── CHANGELOG.md
├── LEARNING.md
├── PROJECT_STATUS.md
└── journal.md