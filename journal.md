# Developer Journal

## Milestone 1

### What I Built

Built the first working version of the News Aggregator that fetches and displays top headlines from the GNews API.

### What I Learned

- How HTTP requests work.
- What a Response object is.
- How JSON is converted into Python dictionaries and lists.
- Why exception handling is necessary.
- Why applications should validate responses before processing data.
- Why using a `main()` function improves program flow.

### Design Decisions

- Stop the application if the network request fails.
- Check the HTTP status code before parsing JSON.
- Show technical error information during development for easier debugging.

### Challenges Faced

- Understanding Response objects.
- Understanding exception objects and `except Exception as e`.
- Understanding why `response` was undefined after an exception.
- Understanding program flow after exceptions.

### Questions for Future

- How should logging be implemented?
- How should configuration be managed?
- How should the project be deployed?
- How should tests be written?