# Lab 9 — H2 reflection (vominhtriet-triseet)

Factor X (Dev/prod parity): our `Dockerfile` and `compose.yaml` build the same image on a laptop, in
GitHub Actions and on a server, so development, CI and deployment all run Python 3.12-slim with the
exact packages from `requirements.txt`. Only the configuration changes between environments: each
machine has its own `.env` (and CI uses the offline stub model), while the image itself never contains
secrets.
