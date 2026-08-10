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
- How configuration can be separated from application logic.
- Why API keys should not be stored directly in source code.
- How `.gitignore` can prevent sensitive or generated files from being tracked.
- How Git stores project history through commits.
- The difference between tracked, untracked, staged, and committed files.
- How to restore a file to its last committed version.
- The difference between a local Git repository and a GitHub repository.
- How a local repository is connected to a remote repository.
- What `origin` means in Git.
- How `git push` sends local commits to GitHub.

### Design Decisions

- Stop the application if the network request fails.
- Check the HTTP status code before parsing JSON.
- Show technical error information during development for easier debugging.
- Separate configuration from application logic.
- Keep the real API key in `config.py`.
- Provide `config.example.py` so another developer knows what configuration is required.
- Keep `config.py` out of Git using `.gitignore`.
- Use Git commits as checkpoints during development.
- Keep the project repository on GitHub for version control and remote storage.

### Challenges Faced

- Understanding Response objects.
- Understanding exception objects and `except Exception as e`.
- Understanding why `response` was undefined after an exception.
- Understanding program flow after exceptions.
- Understanding what Git actually stores for committed files.
- Understanding the difference between the working directory and staging area.
- Understanding why `.gitignore` does not ignore itself.
- Understanding why `git rm --cached` is needed when something has already been staged or tracked.
- Understanding how `git restore` can recover the last committed version.
- Understanding the difference between Git and GitHub.

### Questions for Future

- How should logging be implemented?
- How should automated tests be written?
- How should the project be deployed?
- How should the application be monitored after deployment?
- How should Git branches and pull requests be used?
- How should the application handle more complex API failures?