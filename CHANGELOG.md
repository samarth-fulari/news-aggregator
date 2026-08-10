# Changelog

## Version 0.1.0

### Added

- Initial project structure.
- Connected application to the GNews API.
- Fetching of top headlines.
- JSON parsing.
- Displaying article information.
- Exception handling.
- HTTP status code validation.
- Added the `main()` function for program flow.
- Separated configuration from application logic.
- Added `config.py` for local API configuration.
- Added `config.example.py` as a configuration template.
- Added `.gitignore` to exclude sensitive and generated files.

### Changed

- Moved the API key out of the main application code.

### Notes

This is the first working version of the News Aggregator.

The project is now managed with Git and hosted on GitHub. The real API key is kept locally in `config.py` and is not committed to the repository.