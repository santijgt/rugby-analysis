# Progress log

### 2026-11-23 — Phase 1: Environment setup
- **Time:** 5h (23rd evening + 24th)
- **Did:**
  - Installed Python 3.13 and Git for Windows, configured Git name/email
  - Created the GitHub repo `tracking-camera` and cloned it
  - Added project-specific rules to `.gitignore` (videos, weights, `runs/`, `data/`)
  - Created the `.venv` virtual environment and installed OpenCV
  - Wrote `requirements.txt` and a first README with setup steps
  - Disabled Copilot inline suggestions for this project (`.vscode/settings.json`)
  - Wrote `tools/setup_check.py`: checks OpenCV version, webcam, and frame size
- **Problems:**
  - Downloaded Python's source code instead of the Windows installer → downloaded the `.exe` installer instead
  - `python` not found after install (PATH option not ticked) → re-ran installer, Modify, added to PATH
  - `requirements.txt` saved as UTF-16 by PowerShell `>` → re-saved as UTF-8 (`Out-File -Encoding`)
  - `TypeError` joining text and a tuple with `+` in print → used commas instead
- **Decisions:**
  - Python 3.13 (inside PyTorch's supported range on Windows)
  - venv named `.venv`, ignored by Git; dependencies tracked in `requirements.txt`
  - Folder structure: separate folders by purpose, created only when needed (`tools/` first)
  - Keep `.vscode/settings.json` in the repo as proof AI completions are off
- **Next:** show live webcam video in a window (`cv2.imshow` + `cv2.waitKey` loop)
- **Commits:** 0195e1a, 73d62de, ff278a8, 931268b, d5ce004, 7898237

### 2026-11-24 — Phase 1: Experimenting
- **Time:** 2h
- **Did:**
  - Wrote `experimenting/live_video_01.py`: gives a video feed from the webcam
  - Enabled automatic trimming of white spaces for this project (`.vscode/settings.json`)
  - Wrote `experimenting/live_video_02.py`: lets me draw figures on the camera feed
  - Wrote `experimenting/live_video_03.py`: gives a constant FPS counter on the camera feed of around 20-40 FPS
- **Problems:**
  - Had problems making the exit command using `cv2.waitKey` as i didn't know what to do with its returns
  - Couldn't get the shapes on the coordinates i wanted
  - Had problems using `sys.exit()` and `perf_counter()` because i missed the parenthesis
  - The FPS variable gave me trouble to actually make it appear on screen because `putText()` needed a String, not a tuple
- **Decisions:**
  - Made the exit key for the program 'q'
  - Decided the spot where the shapes would be located
  - Numbered the files on `experimenting/` to give them an order
- **Next:**
  - Smooth out the FPS counter
  - Convert frames from BGR to HSV
  - Detecting colors and finding where it is in the image
- **Commits:** f74a966, cf6e666, 2f2f70a, efadad2

### 2026-11-25 — Phase 1: Experimenting
- **Time:** 5h
- **Did:**
  - Made the FPS counter on `experimenting/live_video_03.py` appear smoother with no big frame spikes
  - Wrote `experimenting/live_video_04.py` which converts the frames to HSV and reads the H/S/V from the center pixel
  - Wrote `experimenting/live_video_05.py` which added the colour mask with `cv2.inRange` while giving it a Gaussian blur to detect a color based on the parameters I specified (Blue in this case)
  - Wrote `experimenting/live_video_06.py` which gives a contour to the color it's detecting and tracks it across the frame, also showing how close or far it is from the center point
- **Problems:**
  - Frames gave a huge spike sometimes, so I instead averaged the frame times and displayed it as FPS
  - At first wrote the coordinates parameters as [x, y], so I swapped the order to [y, x] because arrays go rows first
  - Instead of showing the mask I showed the hsv so it looked like a thermal camera. Had to change from hsv to mask in the parameters
  - Wrote `key(...)` instead of `key = ...`
- **Decisions:**
  - Gave a smoothing of 0.05 as after trying different numbers saw that 0.05 was the best as it's steady enough and can react in 1-2 seconds
  - Set blue as the target color using its HSV values: [110, 110, 110] - [130, 255, 255]
  - Gave a minimum area of 500 when measuring the blob areas as noise stays below it but the blob is much bigger
  - Kept the red square and dot for future aim point and deadzones, but removed the HSV readout
  - Decided that the API i'm using for the project will be the Telegram Bot API
- **Next:**
  - Clean the mask with morphology
  - Show the dx/dy offset
  - Start investigating about YOLOE
- **Commits:** 5e6cee4, 01e5367, 5cc4670, 53698d9, 51ff1d1, e32199d
- **Result:** Phase 1 deliverable is working, but not closed yet as I'll continue with extras before phase 2

### 2026-11-30 — Phase 1: Experimenting
- **Time:** 3h
- **Did:**
  - Wrote `experimenting/live_video_07.py` in which I added a dx/dy offset between the target's center and the camera's center.
  - Recorded test clips with my phone and downloaded some stock videos to start pivoting towards a video analysis rather than a camera's live feed tracking
  - Wrote `experimenting/live_video_08.py` which reads and processes video files instead of the webcam's feed, checks a good reading of the file, and resizes every frame of the video to a fixed width of 960
  - Re-measured the blus HSV so it could match with the one on the `blue.mov` file
- **Problems:**
  - Didn't realize the correct morphology of the new methods, and applied them to `frame` instead of `mask` after `findContours`so it was never actually used. Fixed by giving it to `mask` right after `inRange`
  - While resizing I was resizing the `VideoCapture` instead of `frame` and would then overwrite `video` with an image. This also gave me problems with the crosshairs since it's position was calculated on the older frame rather than the new one. Fixed it by resizing every frame inside the loop
  - The blue wasn't being detected in the phone video as it displays colours differently, so I had to reuse `experimenting/live_video_04`'s HSV range meter to match it to the phone video.
- **Decisions:**
  - Made it so that the dx/dy offset is interpreted as: Down/right = negative and up/left = positive
  - Made the kernel's size 9x9 and opted for closing then opening to clean the `mask`'s noise
  - Made the resizing size 960 as it proved to be the most middle ground between too large and too small in testing
  - Decided to take the direction of the project into something that will be more specialised in rugby and hopefully grow it more sports in the future. The idea is to make a web app that analyses recorded rugby matches and outputs a broad analysis of the game delivered in a PDF file
- **Next:**
  - Find real rugby footage
  - Install YOLO and measure processing times
- **Commits:** df99753, a2477f9, 7ed2f78, 41932a8

### 2026-12-01 — Phase 1: Experimenting
- **Time:** 3h
- **Did:**
  - Installed PyTorch(CPU Build) and Ultralytics in the venv and added them as requirements in `requirements.txt` with the full `pip freeze`
  - Added the `--extra-index-url` so the `+cpu` PyTorch version can be found when initializing the repo in another machine
  - Wrote `yolo_01.py` and used YOLO26 nano as the model for detection on video files, with the boxes drawn by `plot()` and the detection time measured in ms
  - Measured 38-41 ms per frame on the laptop's cpu which matched Ultralytics own timing, so a full 80 minute match would take about 80 minutes to process.
  - Installed Docker Desktop and configured it accordingly. Tested it by running hello-world
  - Built and ran my own image in `experimenting/docker_hello/` which executed a simple python file
- **Problems:**
  - When updating `requirements.txt`, had problems updating as having the file open in VS would overwrite the new changes with the old ones, so I had to close the app and try again
  - The YOLO frame timing showed 0 as I didn't realize `:.0f` was rounded to zero decimals, so fixed it by multiplying the result by 1000 before printing it
  - Accidentally deleted a variable I needed (`x_axis`) and committed the change, so I had to restore it and commit the fix
  - Had problems using `docker run` as I didn't know the Docker Desktop app had to be open and running the Docker engine to use it
- **Decisions:**
  - Using PyTorch from the CPU index
  - Using YOLO's nano model
  - Decided for Docker as the deployable as it seemed the most suitable for my project on GitHub
- **Next:**
  - Choose the web stack
  - In Docker: `RUN pip install`, ports, then the real Dockerfile
  - YOLO experimenting: `imgsz`, analysing fewer frames per second
- **Commits:** c768d36, 5fc8ff2, a2ee844, ba0d1d0

### 2026-12-02 — Phase 2: Production start, frontend skeleton
- **Time:** 5h
- **Did:**
  - Moved `LOG.md` to `docs/` to keep the files more organised
  - Created the frontend of the app with Vite CLI (React + TypeScript, ESLint) and learnt the fundamentals of it. `package.json` and its scripts, `node_modules` vs `package-lock.json`, how the app start flow works (`index.html` -> `main.tsx` -> `App.tsx`), the different components and the states
  - Added Prettier, adding the scripts `format` and `format:check` which review my code's format automatically to keep it standardized across the whole project, and format-on-save in VS Code
  - Configured the `@/` alias using TypeScript `paths` and Vite `resolve.alias`
  - Installed React Router v8 and set up 3 routes (`/`, `/upload` and `/about`) with placeholder pages
  - Assigned the global theme for the frontend (colours, fonts, spacing) and bundled fonts
  - Added the header navigation, reusable buttons, pitch markings to decorate and the Home screen
- **Problems:**
  - `npm run dev` was failing as I was trying to execute it from the root of the project, but had to execute it through `frontend`
  - Prettier wasn't executing the scripts right because I forgot to add the `.` after the script, to specify the files in which it had to be used
  - `vite.config.ts` was giving an error as `resolve` was being given a list instead of an `alias` object. Fixed it by nesting it correctly
  - `build` would fail as I had demo leftovers(`useState` and unused imports), so I had to delete them for it to work
  - Had problems with `index.css` because I deleted the file but didn't update the import so had to import the theme instead
  - The theme wasn't applying as `global.css` was importing itself instead of `tokens.css` so I had to fix the imports for it to work
- **Decisions:**
  - Using ESLint over Oxlint with no Vite DevTools as it's the standard with React hook rules
  - Make the Prettier style matching to Vite's format with no semicolons and single quotes
  - Write the routes in lowercase as it's the conventional for web addresses
  - Ask the AI to make the frontend's presentation, while I make the logic and tooling so I can focus on the app's functionality rather than the styling
  - Decide on the general design's colour, accents, font, etc
  - Kept the AI Log local until it's done using `.gitignore` as to not mess with the Repo
- **Next:**
  - UploadMatch and About screens
  - FastAPI skeleton (`backend/`) with a `/health` endpoint
- **Commits:** dcf5a01, 317b255, 46abe8e, 4af5d19, e4161bf, 118e890, f787f1a, 664b2e7, 85d9e43, df352fb, 502e88b, 6e1f633, 6ccf10d

### 2026-12-03 — Phase 2: Frontend screens and backend skeleton
- **Time:** 4h
- **Did:**
  - Finished the UploadMatch and About screens of the `frontend/` with the AI's design and my logic
  - Added my first React state in `frontend/UploadMatch.tsx` including a controlled camera-type choice, the chosen file showing its full name, drag & drop with highlights, the start button not being able to be clicked until all the required fields are filled, and `preventDefault()` on submit
  - Merged the README change I made on GitHub since the old README wasn't up to date with the direction the repo was taking
  - Started the `backend` by intializing its own venv, writing `pyproject.toml`, the `rugby_analysis` package with an src layout, an editable install, and a FastAPI app with a `/health` endpoint. All tested in the browser and the `/docs`
  - The frontend skeleton is complete as of today
- **Problems:**
  - The radios weren't following the state as only `onChange` was there, so I had to add a `checked` (a controlled input)
  - The file wasn't being stored as `onChange` saved the old value, and `value` can't be set on a file input, so I wrote the condition `event.target.files?.[0] ?? null` which checks for a file, and if it doesn't find one, remains as null
  - Drag & drop didn't work as the handlers were on a hidden 1 pixel input, so I had to move them to `<label>`
  - The ternary that adds the highlight was on the file-name span so I moved it to `<label>`
  - Last night I modified the README directly on GitHub and forgot to make a pull today to update it which created a merge commit. From now on I'll `git pull` before every session
  - `pyproject.toml` was "missing" as it was stored in `backend/.venv` so I had to move it back into `backend/`
  - Forgot to change the venv I was using when starting with the backend, so it was showing some imports as wrong. Just switched to the right venv and it was fine
  - When trying out the FastAPI app, I was searching for `/` instead of `/health` so I wasn't getting any results back. Only had to change the URL
- **Decisions:**
  - The backend gets its very own venv without PyTorch for now, so it installs only what it uses, and its Docker image stays small
  - Decided on `pyproject.toml` + setuptools + src layout, with an editable install as it's the modern standard. An editable install also allows to make edits without reinstalling
  - Using `fastapi[standard]` which includes Uvicorn and the `fastapi` command
  - A `/health` endpoint returning `{"status": "ok"}` to verify functionality
- **Next:**
  - A test for `/health` (pytest), configuration from environment variables, CORS
  - Dockerfiles for frontend and backend
  - Adding the AI LOG for today about the styling of the pages
- **Commits:** fc7421d, 39a2b54, 0089c59, 7c7f052, 9d30894, 99102b8, 311bd7c

### 2026-12-04 — Phase 2: Backend tests, configuration and Docker images
- **Time:** 2h
- **Did:**
  - Added `pytest` as an optional dev dependency in `backend/pyproject.toml`, so it's only installed for development and stays out of the Docker image
  - Wrote the first test, `backend/tests/test_health.py`, using FastAPI's `TestClient` to check that `/health` returns status 200 and
  `{"status": "ok"}`
  - Wrote `core/config.py` with `DATA_DIR`, read from the `RUGBY_DATA_DIR` environment variable (default `data`) and wrapped in `Path`, so each machine or container can choose where data is stored without changing code
  - Removed the `okReturn` variable and just added the value directly into `/health` as it wasn't being used anywhere else
  - Added pip-tools and generated `backend/requirements.txt` with `pip-compile` resulting in 59 packages and their exact version excluding dev tools
  - Wrote `backend/Dockerfile` giving it the order of installing the dependencies before copying the code to take advantage of the cached steps and its `.dockerignore`. Built the Docker and checked `/health` and `/docs`
  - Wrote `frontend/Dockerfile` (Node 22 builds the app, nginx serves only `dist/`), `nginx.conf` with the `try_files` fallback so React routes work when reloaded or opened directly instead of giving a 404 error, and it's `.dockignore`. Built and tested it
- **Problems:**
  - In `test_health.py` I was importing the whole module instead of the `TestClient` class. Fixed it by writing `from fastapi.testclient import TestClient`
  - In `test_health.py` I was passing the whole `main.py` file instead of the `main.app` object to `TestClient()`
  - In `config.py` I had the `Path(os.environ.get())` nesting reversed which would crash on import. I checked it with `python -c`
  - In `backend/Dockerfile` line 4: used `CMD` instead of `RUN` to install the requirements (`RUN` runs during the build, `CMD` when the container starts)
  - In `backend/Dockerfile` line 5: forgot to copy `pyproject.toml` and `src/` before installing the package, and the final `.` in `pip install`
  - In `frontend/Dockerfile` line 3: a comma between the files in `COPY` (Docker arguments are separated by spaces only)
- **Decisions:**
  - Configurations come from the environment variables with defaults, prefixed with `RUGBY_`
  - Used a lock file generated with `pip-compile` instead of only pinning FastAPI, so every sub-dependency is fixed too and builds are reproducible. `requirements.txt` is never edited by hand, since it could mess up the requirement versions
  - Uvicorn listens on `0.0.0.0` inside the container so it can be reached from outside
  - Chose nginx as the frontend web server because it's the industry standard and it will forward `/api` to the backend so everything shares the same address
  - The `/api` proxy is added with `docker-compose` because nginx can't start if it doesn't find the backend
- **Next:**
  - `docker-compose.yml` to run both containers together
  - A volume for `/data`
  - The `/api` proxy in `nginx.conf`
  - `.env.example`
  - The frontend's first call to `/api/health` from `services/`
- **Commits:** 64ab2ce, 2b85ceb, 9662736, 734a9d2, 6934d25, 783109c, d62bfd3, 99171fb, a95ff69

### 2026-12-05 — Phase 2: Docker Compose, reverse proxy and first frontend-backend connection
- **Time:** 2h15
- **Did:**
  - Moved the backend routes under `/api` (`/api/health`, `/api/docs`, `/api/openapi.json`) for when nginx asks for them, and updated the test
  - Wrote `docker-compose.yml` to run both container images at the same time with a single command, with only the frontend published to my PC
  - In `docker-compose.yml`, I added a `rugby-data` volume and `RUGBY_DATA_DIR=/data` in the backend
  - Added a reverse proxy in `nginx.conf` so `/api...` is forwarded to `backend:8000` over the Compose network
  - Wrote `services/health.ts` and connected it in the Header with `useState` and `useEffect`, using the new BackendStatus indicator (designed by Claude). Tested "Server ready", and "Server offline" responses
  - Added Vite's dev proxy, so `npm run dev` and `fastapi dev` work the same way as Docker only for development
  - Made the frontend port configurable with `FRONTEND_PORT` in a `.env` (Default 8080), and added `.env.example` so it can be uploaded to GitHub as a guide
- **Problems:**
  - In `docker-compose.yml` I mixed up YAML lists and mappings: line 5 combined both `environment` formats (`- RUGBY_DATA_DIR:/data`), while fixing it I removed the dash that the service's volumes list needs (line 7), and the top-level volume (line 17) was first a list item and then was missing its final `:`
  - In `nginx.conf` line 10: `proxy_pass http://backend/api/health:8080;` had a path after the address, the wrong port (8080 is my PC's door to the frontend; Uvicorn is on 8000) and the port in the wrong place so I had to correct the mistakes
  - `/api/health` kept showing an empty React page because the browser had cached the old page. `fn + f5` fixed it
  - In `health.ts` I was comparing the whole object with `'ok'` instead of doing `data.status === 'ok'`
  - In `Header.tsx`, `useState` was written without `[value, setter]` and was giving an unneeded `| null` as I was guiding myself with the other times I had used `useState`
  - In `vite.config.ts` I had a similar mistake to the last. I was using `fileURLToPath(new URL('http://backend:8000'))`, as it was the one I had used before in the file instead of writing it correctly
- **Decisions:**
  - Kept the `/api` prefix in the backend, so paths are the same everywhere and `/docs` works behind the proxy
  - The backend isn't published to my PC: only nginx reaches it, inside the Compose network
  - A named volume for `/data`, only on the backend, because it's the only part that writes files
  - The health service returns `true`/`false` and also checks the JSON body
  - The root `docker-compose.yml` is for development only; the published version in `deploy/` will download the images from ghcr.io
  - Only host-dependent settings go in `.env`. `RUGBY_DATA_DIR` stays in the compose file because `/data` is the same inside every container
- **Next:**
  - GitHub Actions: build both images on every push and publish them on ghcr.io
  - Decide public or private images; tag `v0.1.0`
- **Commits:** 1068dbb, afb4642, 87d3746, ec410cb, 4a4705c, a68d1df, f3571ce, 042aa0d

### 2026-12-06 — Phase 2: GitHub Actions publishing the images to ghcr.io
- **Time:** 50min
- **Did:**
  - Learned what CI/CD is and how GitHub Actions works: workflows, triggers, jobs, runners, steps (run: vs uses:), the registry, image tags and GITHUB_TOKEN
  - Wrote `.github/workflows/publish-images.yml`. On every push to `main` (or a `v*` tag), a GitHub runner downloads the code, logs in to ghcr.io and builds and pushes both backend and frontend images
  - Each image is tagged `latest`, sha-<commit> with the commit that relates to it and the version number (when a `v*` tag is pushed), using `docker/metadata-action`
  - Watched the first run in the Actions tab, made both packages public, and tested it with docker pull from my PC without logging in
  - Removed the old manual images (`rugby-backend`, `rugby-frontend`) and the leftover dangling images to make space for later
- **Problems:**
  - `publish-images.yml` line 8: wrote `permission:` instead of `permissions:`, and lines 9–10 had the permissions mixed up (packages: read and an images permission that doesn't exist). Then I gave `contents: write` when the it only needs `read`
  - I indented the backend's `with:` block, so GitHub would have rejected the workflow
  - `docker pull` failed with a at first because Docker Desktop wasn't open
- **Decisions:**
  - Public images, so the launcher then needs no login. Will probably be private later
  - `GITHUB_TOKEN` instead of a password to reduce leaking risks
  - Least privilege: contents: read and packages: write only
  - Three kinds of tags: `latest` for the launcher, `sha-` to pinpoint any past version, and version numbers for releases
  - The `v0.1.0` tag waits until Dec 10–11, so it marks the exact version shown at the demo
- **Next:**
  - `deploy/:` a compose file that uses the published images, plus Iniciar.bat and Detener.bat (with a check that Docker Desktop is open)
  - Checkpoint: the whole pipeline working end to end
- **Commits:** 7bbbffe

### 2026-12-07 — Phase 2: The launcher (deploy folder) and the Dec 7 checkpoint
- **Time:** 35min
- **Did:**
  - Made the repo public as of now but will make it private after the first demo
  - Wrote `deploy/docker-compose.yml` with the same attributes as the dev version, but with `image` instead of `build`. Also gave it the name `rugby-analysis`
  - Added `name: rugby-analysis-dev` to the root compose file so the dev and deploy versions don't share containers on my PC
  - Wrote `deploy/Iniciar.bat`. It checks that Docker Desktop is open, downloads the latest images, starts the app and opens the browser, with a Spanish message for each step and each possible error
  - Wrote `deploy/Detener.bat`. It uses the same Docker check, then `docker compose down` (without `-v`, so the data in the volume is kept)
  - Added `.gitattributes` so `.bat` files always get Windows line endings (CRLF), on any PC and in GitHub downloads
  - Tested that the `deploy/` scripts worked
- **Problems:**
  - Both compose files had the same project name (the folder name), so one would have replaced the other's containers. Fixed with `name:`
  - In `Iniciar.bat` I wrote `>null` instead of `>nul`, which would have created a file called `null`
  - The `.bat` files were stored with `LF` line endings in the repo, which `cmd` doesn't handle well
- **Decisions:**
  - Public images and repo until after the demo
  - The professor will get the `deploy/` folder to check it works
  - Messages in Spanish and without accents
  - `Detener.bat` uses plain `down`, never `-v`, so the data is never deleted
  - The `v0.1.0` tag and a GitHub release with `deploy.zip`
- **Next:**
  - Repo cleanup
  - New favicon, and use its push to test that a change reaches the launcher
  - Updating the README
- **Commits:** c8c2a05, ccbef13, ac4beb2, f391f73

### 2026-12-08 — Phase 2: Repo cleanup, favicon, README and tests before publishing
- **Time:** 1h
- **Did:**
  - Deleted the Vite template leftovers (`frontend/public/icons.svg`, `frontend/README.md`) with `git rm`
  - Moved the Phase 1 files into `experimenting/`: `requirements.txt` and `setup_check.py` with `git mv`, and `yolo26n.pt` with a normal move (it's ignored, so Git doesn't track it). Removed the empty `tools/` folder
  - `yolo_01.py` now loads the weights from the script's own folder (`Path(__file__).parent`), so it works from any folder and Ultralytics doesn't download a new copy
  - New favicon (rugby goalposts) and page title `Rugby Analysis`, designed by Claude. Pushing it also tested the whole pipeline: the new icon reached the launcher
  - README rewritten in English with How to use it, Development (with and without Docker, checks, publishing) and Experiments, and tested from a fresh clone
  - Added a `test` job to the workflow: it runs pytest and the frontend's lint, format check and build, and `publish` waits for it with `needs: test`
  - Reordered `.gitattributes` (general rule first) and added `deploy/.env.example`
- **Problems:**
  - Moved the `tools` folder in the File Explorer after `git mv`, which left `setup_check.py` in `experimenting/tools/` and a broken rename in Git
  - My first README draft described the steps instead of giving the commands, and the Experiments setup had a `cd experimenting` that would have broken the requirements path
  - `npm run format:check` failed on `health.ts` because my local copy had Windows line endings. Fixed with `npm run format`
- **Decisions:**
  - The README stays in English, like the code and the LOG. The Spanish documents are separate
  - Build file paths from the script's location (`__file__`) instead of from the current folder
  - Nothing is published unless the tests and checks pass, so `latest` is always a working version
- **Next:**
  - Documents with the planning chat (README description, `ARQUITECTURA.md`, DI document)
  - Test the launcher on another PC, the `v0.1.0` tag and a GitHub Release with `deploy.zip`
- **Commits:** ac6b6f9, 1a706a2, 9468da7, eb9ce84, 3344b6e, e0e8eaa, b39bae8

### 2026-12-09 — Phase 2: Documents and the v0.1.0 release
- **Time:** 40min
- **Did:**
  - Reviewed the documents drafted with the planning chat: the README's Description and Stack sections, `ARQUITECTURA.md` and the DI document
  - Kept `docs/ARQUITECTURA.md` out of the repo (in `.gitignore`), with my professor's agreement
  - Set the frontend version to `0.1.0` with `npm version 0.1.0 --no-git-tag-version`, which updates both `package.json` and `package-lock.json`
  - Created the annotated tag `v0.1.0` on a commit that passed CI, and pushed it. The workflow built the images again and tagged them `0.1.0`
  - Created `deploy.zip` with `Compress-Archive`, outside the repo
  - Published the GitHub Release `v0.1.0` with release notes and `deploy.zip` attached, and tested it by downloading and running it
- **Problems:**
  - Accidentally restored old files from the Recycle Bin (the Vite demo files and an empty `docker/metadata-action@v6` file), which appeared as untracked in `git status`. Deleted them
- **Decisions:**
  - Annotated tag (it stores who, when and a message) instead of a lightweight one
  - The zip's compose file keeps `:latest`, so the launcher always gets the newest version. The `0.1.0` images stay available
  - The zip isn't committed: it's a release file, not source code
- **Next:**
  - Test the launcher on another PC
  - AI-use log summary and the study session
  - Final check and hand in on Dec 11
- **Commits:** 16f8f92, 72a1711, affb022, 90b468d (+ tag `v0.1.0`)

### 2026-12-11 — Phase 2: Match upload on a feature branch
- **Time:** 2h
- **Did:**
  - Changed the stack on the About page from YOLO to RF-DETR on `main`, so the demo shows the detector we're going to use
  - Created the `feature/upload` branch so the new work doesn't reach `main` (and the professor's `latest`) until after the demo
  - Wrote `api/matches.py` with its own router and a `POST /api/matches` endpoint that receives the video and the camera type, and connected it in `main.py` with `include_router`
  - The endpoint saves the video in chunks of 1 MB under a name generated with `uuid`, so it never loads the whole file in memory and the user's file name isn't used
  - Added validation in the backend: `Literal` for the camera type (422 if it's not `fixed` or `following`) and a 415 error if the file isn't MP4 or MOV
  - Wrote `tests/test_matches.py` with three tests (valid upload, wrong camera type, wrong file type), using `tmp_path` and `monkeypatch` so they don't save anything in my real `data` folder
  - In `nginx.conf` I added `client_max_body_size 10G` and `proxy_request_buffering off`, so big videos can go through nginx
  - Wrote `services/matches.ts` to send the form with `FormData`, and connected it in `UploadMatch.tsx` with an async `handleSubmit` and the upload states, using the new UploadFeedback messages (designed by Claude). Tested the upload, and the error when the backend is stopped
- **Problems:**
  - In `matches.py` I imported `Path` from `fastapi` instead of `pathlib`, which is a different thing with the same name
  - The line that builds the file name mixed `/` and `+` (Python does `/` first) and had a double dot, as `.suffix` already includes it
  - In `matches.ts` I was sending the file as `'file'` instead of `'video'`, typed the answer as a `boolean`, wrote the URL without the `/` at the start and used `${}` inside single quotes, so I had to correct the mistakes
  - `FormEvent` doesn't exist in the React version I have, it's now called `SubmitEvent`
  - Without the nginx settings, any video over 1 MB gave a 413 error in Docker
- **Decisions:**
  - New features go on branches until the demo is done
  - The server decides the file names, to avoid two files with the same name and paths like `../`
  - The backend checks its own input and doesn't trust the frontend
  - The upload service throws the error so the page can show it, instead of returning `false` like `isBackendOnline`
  - Use the two terminals while coding and Docker as the final check
- **Next:**
  - Test the launcher on another PC, the AI log summary and the study session before the demo on Monday
  - After the demo, merge `feature/upload` and start testing RF-DETR on the laptop CPU
- **Commits:** d0ae157 (main); e0c3f02, aaaaaa1, 1ddf791, 0d76661, 50ffe29, 5701aa8, 6f5c8f8, d2d9e82 (feature/upload)

### 2026-12-14 — Phase 1: RF-DETR on the laptop CPU (+ merging the upload)
- **Time:** 2h20 (22min on Dec 11 night + 2h today)
- **Did:**
  - Created the `experiment/rfdetr` branch from `main` and installed `rfdetr` in the root `.venv` with the CPU index, checking that PyTorch stayed `2.15.0+cpu`. Updated `experimenting/requirements.txt` with `pip freeze` and added back the `--extra-index-url` line
  - After the demo, merged `feature/upload` into `main` with my first pull request (#1), and then merged `main` into `experiment/rfdetr` so the log entries don't conflict later
  - Wrote `experimenting/rfdetr_01.py` based on `yolo_01.py`: it times only the detection, draws the boxes of the people myself and prints the average ms per frame without the first 5 frames
  - Compared YOLO and RF-DETR Nano on the same clip, then tried the optimized predictor (`model.inference()`) and different thresholds
  - Got a rugby clip from Pexels (`data/rugby.mp4`, following camera, two different kits, rucks and a crowd in the stands)
  - Wrote `experimenting/rfdetr_02.py` with the model chosen in a `MODEL_CLASS` constant, and compared Nano and Small on the rugby clip
  - Added `*.pth` to `.gitignore`
- **Results:**
  - YOLO26n: ~60 ms per frame on `people_moving.mp4`
  - RF-DETR Nano: ~199 ms, and ~173 ms with the optimized predictor (`people_moving.mp4`); ~189 ms on `rugby.mp4`
  - RF-DETR Small: ~330 ms (`people_moving.mp4`) and ~325 ms (`rugby.mp4`), about 1.7 times Nano
  - Threshold 0.3 gave false boxes and duplicates, and 0.4 didn't change much, so I kept 0.5
  - Both models detect people close to the camera well. Small finds some of the far players better, but neither can tell apart the players inside a ruck
- **Problems:**
  - In `rfdetr_01.py` I wrote `RFEDTRNano` instead of `RFDETRNano`, imported `COCO_CLASSES` from the wrong place, used `COLOR_BAYER_BG2RGB` instead of `COLOR_BGR2RGB` and still had YOLO's `results[0].plot()`
  - I was creating the `times` list inside the loop, so it only kept the last frame
  - `optimize_for_inference()` doesn't exist in the RF-DETR version I have (1.13.1). It's now `model.inference()`, which returns a separate predictor
  - In `rfdetr_02.py` I put the `()` in `MODEL_CLASS = RFDETRSmall()`, so it was holding a model and not the class
  - VS Code showed the imports as errors because it still had `backend\.venv` selected as the interpreter
  - Git opened Vim for the merge message, which I closed with `:wq`
- **Decisions:**
  - YOLO stays in `experimenting/` as the speed reference, it never goes into the product
  - Install plain `rfdetr`, never `rfdetr[plus]`, because the bigger models have a different licence
  - Detection results only count on rugby footage, not on the other clips
  - Use Nano for now with frame sampling (about 30 minutes per match at 2 frames per second), and keep the model easy to change
  - Rucks will be treated as one position on the pitch instead of trying to separate the players
- **Next:**
  - Tracking with ByteTrack so players keep their identity through the rucks
  - Only count the people on the pitch (not the crowd)
  - Get fixed-camera footage from the halfway line and test Small again there
- **Commits:** 2a16499 (Dec 11); 28a1bdb (PR #1 on main); c9b96f4, 916e09a, f03ee53, 22d01fd, c216e39 (experiment/rfdetr)

### 2026-12-15 — Phase 1: tracking with ByteTrack and the ball test
- **Time:** 1h40 (1h in the afternoon + 40min at night)
- **Did:**
  - Installed `trackers` in the root `.venv`, because the ByteTrack that came with `supervision` was removed in the version I have (0.33.2), and updated `experimenting/requirements.txt`
  - Wrote `experimenting/rfdetr_03.py`: Nano + `ByteTrackTracker`, only with the people detections, drawing each player's ID above his box and timing the tracker separately from the detection
  - Wrote `experimenting/rfdetr_04.py` to test the ball (`sports ball` in COCO): the model predicts with a low threshold so ByteTrack also gets the weak boxes, and the ball has its own threshold (0.3). It draws the ball in yellow with its confidence and prints the % of frames where a ball was found. The tracker now uses the FPS of the video instead of a fixed 30
  - Got a second clip from Pexels (`data/rugby2.mp4`, fixed camera at the halfway line, 4K at 60 fps) because in `rugby.mp4` the ball was almost never visible. Link: https://www.pexels.com/video/rugby-game-action-on-outdoor-field-40673791/
  - Compared Nano and Small on the new clip with the whole script (people + tracking + ball), and tried the ball threshold at 0.1 and 0.2
- **Results:**
  - On `rugby.mp4`, Nano + tracking: ~168 ms per frame. Most IDs stayed the same, only one player lost his number in a ruck and it was given to another one
  - The tracker takes about 1 ms per frame, so almost all the time is the detection
  - Ball on `rugby.mp4`: nothing above 0.3. At 0.1 it found background things, and the real ball only for a few frames
  - On `rugby2.mp4`:

    | Model | ms per frame | Tracker | Frames with a ball |
    |---|---|---|---|
    | RF-DETR Nano | 154 | 0.8 ms | 0.5% |
    | RF-DETR Small | 312 | 1.0 ms | 7.2% |

  - All the balls Small found were the real ball, no false positives. At 0.2 it gave more wrong boxes than real ones, so 0.3 stays
  - For the players both models were about the same (Small a bit better with the far ones), and in the scrum no one is told apart. The IDs were good on both with the fixed camera
- **Problems:**
  - `PERSON_ID` was the text `"person"`, but `class_id` is a number (1 for person, 37 for the ball)
  - I was drawing the boxes before `tracker.update()`, so there were no IDs yet, and I compared the whole `tracker_id` array with `-1` instead of each ID inside the loop
  - `putText` had the arguments in the wrong order, a fixed position and a decimal thickness
  - In `rfdetr_04.py` I didn't start the ball counter at 0, used `tracker_id` on the balls (they aren't tracked), formatted the whole confidence array instead of one value, and `(255,255,0)` is cyan in OpenCV, not yellow (it uses BGR)
- **Decisions:**
  - Keep ByteTrack, it's good enough with the fixed camera and costs nothing in time
  - Keep Nano for the players. Small is twice as slow and only a bit better
  - The pretrained model isn't enough for the ball with either size, so it will need fine-tuning. The input size seems to be what helps the most, so it's something to test then
  - Ball threshold at 0.3
- **Next:**
  - Tell the professor that the ball needs fine-tuning and ask which stats really need it
  - Only count the people on the pitch (not the crowd)
  - Try a longer `lost_track_buffer` and BoT-SORT for the following camera
- **Commits:** b82d7ee, 255c976, 0c465d8 (experiment/rfdetr)

### 2026-12-16 — Phase 1: first stats with the ball, pitch filter and team colours
- **Time:** 4h45 (3h30 in the afternoon + 1h15 at night)
- **Did:**
  - Chose the first stats that can use the ball: territory (% of time the play is in each half) and later possession (which team has the ball)
  - Wrote `experimenting/rfdetr_05.py`: every frame it calculates a "play point", which is the centre of the ball when it's detected, and if not, a point worked out from the players' feet (bottom centre of each box). Drew the halfway line (`HALFWAY_X`) and counted the frames on each side to get the % at the end
  - Added a pitch filter: a polygon (`PITCH`) that follows the far side and the touchline, and `cv2.pointPolygonTest` checks if each player's feet are inside it. Used a mouse click callback to get the exact coordinates of the frame
  - Changed the average of all players for the densest group: for each player I count how many players are closer than `NEIGHBOUR_DISTANCE`, and the play point is the middle of the biggest group
  - Wrote `experimenting/rfdetr_06.py`: only guess the play point when there's a real group (`MIN_GROUP = 4`), and team colours. It takes the average colour of each player's shirt, collects them during the first 60 frames and uses k-means (`cv2.kmeans`, k = 2) to find the colour of each team. After that, every player goes to the closest team colour and his box is drawn in that colour
  - My professor gave me his team's YouTube channel with their matches. Instead of downloading from YouTube, I asked him for the original files and permission to use them for training
  - Started preparing the fine-tuning: decided the classes (`player`, `ball`, `referee`) and installed Label Studio with Docker (only on localhost, port 8081, with a volume), and created a practice project
- **Results:**

  | Version (`rugby2.mp4`) | Left | Right |
  |---|---|---|
  | Average of all people | 4.1% | 95.9% |
  | Only confirmed players | 99.2% | 0.8% |
  | Pitch filter + average | 96.8% | 3.2% |
  | Pitch filter + densest group | 11.9% | 88.1% |

  - The real answer is in between: the scrum is on the right at the start and then the play goes to the left. The densest group works for scrums and rucks, but when the ball leaves the scrum the players stay together for a moment and the point stays there
  - The ball is only detected in about 2% of the frames, so almost all the time the play point is a guess
  - k-means separates both teams correctly most of the time. The referee gets put in one of the teams because there are only two groups
- **Problems:**
  - The crowd was counted as players: their boxes had low confidence and no ID (`-1`), so they weren't drawn but they were still in the average
  - The players in the scrum also had no ID, so counting only the confirmed players lost the scrum. The pitch filter fixed both problems
  - My first diagonal of the pitch followed the dashed line, which is inside the pitch, and left the scrum out. The right one is the solid touchline
  - The coordinates taken from screenshots were wrong because the window is bigger than the frame and has the title bar on top
  - In `rfdetr_05.py` I used `x1, y1, x2, y2` before creating them, replaced the totals instead of adding to them (`=` instead of `+=`) and created the counters outside the loop, so they never went back to 0
  - The players' total wasn't divided by the number of players, and the dot was drawn after the loop, when the video had already finished
  - In `rfdetr_06.py` the shirt crop wasn't centred, the empty crops of far players weren't checked, and the team decision wasn't indented inside the `else`, so it crashed during the calibration
- **Decisions:**
  - Play point: the ball when it's detected, and if not, the densest group of players inside the pitch, only if it has at least 4 players. If there's neither, the frame doesn't count
  - Use the feet (bottom of the box) as the position of each player, because that's the point that is on the grass
  - Stop improving the guess: the real solution is a fine-tuned model that sees the ball
  - Teams found automatically with k-means, learnt once at the start and not every frame
  - Footage: original files from the club with written permission, never downloaded from YouTube. The videos stay private in `data/`
  - Fine-tuning classes: `player`, `ball` and `referee`. Labelling in Label Studio running locally in Docker
- **Next:**
  - Script to extract frames from a video, and practise labelling with the Pexels clips
  - Pre-labelling script so the model suggests the player boxes
  - Possession stat, and handle the referee (k = 3 or ignore him)
- **Commits:** 1e52646, a37e792 (experiment/rfdetr)

### 2026-12-17 — Phase 1: first labelling and pre-labelling for the fine-tuning
- **Time:** 2h55 (25min on Dec 16 night after the log + 2h30 today)
- **Did:**
  - On Dec 16, after the log: organised `experimenting/` into numbered folders by topic (`00_docker_hello` to `05_stats`) and updated the path in the README. My professor sent me a full match from his team (`data/rugby3.mp4`, 85 min, 720p, following camera)
  - Wrote `experimenting/06_fine_tuning/extract_frames.py`: it goes through the video with `grab()` and only gets the image with `retrieve()` every 5 seconds, then saves it with the frame number in the name. Got 1020 frames from `rugby3.mp4` in `data/frames/rugby3/`
  - Labelled my first 34 frames by hand in Label Studio (`player`, `ball`, `referee`) and timed it. Made labelling rules so all the frames are done the same way
  - Exported the labels as a backup in `data/labels/` (COCO zip and Label Studio JSON)
  - Recreated the Label Studio container with the frames folder as a read-only volume and local files enabled, so Label Studio can open the images from my folder. Created the `rugby3` project with a local files storage
  - Wrote `experimenting/06_fine_tuning/prelabel.py`: it runs the pretrained model on every frame and writes the boxes it finds (players and balls) as a JSON that Label Studio can import as suggestions, so I only have to correct them. Ran it and got `data/labels/rugby3_tasks.json`
- **Results:**
  - Labelling by hand: 34 frames in about 1 hour, around 1 min 45 s per frame. 400 frames would be about 12 hours, so the pre-labelling is needed
- **Problems:**
  - In `extract_frames.py` the folder was a text instead of a `Path`, `mkdir` and the print were inside the loop, the loop never ended because I didn't check `grab()`, and `imwrite` had the folder instead of the file name
  - In Label Studio local file serving said it was disabled. It needed the environment variables written in two ways (with and without `LABEL_STUDIO_` at the start)
  - In `prelabel.py` I wrote `label: "player"` instead of `label = "player"`, used two `if` instead of `elif` (so all the players were skipped), used the box values before creating them, and `json` can't save NumPy numbers so they needed `float()`
  - Scrums and groups of players are the slowest frames to label
- **Decisions:**
  - Label 300 to 500 frames, not all of them: every second frame, skipping the useless ones and looking for frames where the ball is visible
  - Labelling rules: one box per player I can identify (even if the boxes overlap), never one box around a group, the referee and touch judges as `referee`, and no spectators, substitutes or coaches
  - Split by time inside `rugby3`: first half for training, a part of the second half for validation, and test with `rugby2.mp4` because it's a different match
  - Back up the labels after every labelling session
  - For later (after the MVP): a loop so the model gets better with use. The app saves the frames it finds difficult, I correct them in Label Studio, and a new model is only released if it's better on the same test set
- **Next:**
  - Import `rugby3_tasks.json` in the `rugby3` project and label the first half of the match
  - Find match recorded with a fixed camera at halfway
- **Commits:** b2a3128, 39be6d1, 7cad434 (experiment/rfdetr)

### 2026-12-18 — Phase 1: labelling with Large, dataset and first fine-tuned model (v1)
- **Time:** 3h35 (10:46–13:50 + 14:43–15:17; the training on Colab ran on its own in between)
- **Did:**
  - Labelled 32 frames with the suggestions from Nano, and then changed `prelabel.py` to use `RFDETRLarge`. It skips the frames I had already labelled (it reads the names from my export) and only makes tasks for every other frame. Deleted the old empty tasks and imported the new ones
  - Kept labelling with the Large suggestions, one frame every 20 seconds of the match, until I had 120 frames that cover the whole first half (minute 0 to 40). Exported a backup after labelling
  - Wrote `experimenting/06_fine_tuning/make_dataset.py`, step by step: it reads the Label Studio export, changes every box from percentages to pixels in the COCO format (`[x, y, width, height]`), sorts the frames by time and puts the last 20% in `valid` and the rest in `train`, with a copy of each image and an `_annotations.coco.json`
  - Uploaded the dataset to my Google Drive (private) and trained the first model (v1) with `RFDETRLarge` on a free Colab GPU (Tesla T4): 50 epochs maximum, batch 4 with gradient accumulation 4, and early stopping. Downloaded the best weights to `data/models/rugby_large_v1.pth`
  - Started training the same dataset with Nano (v1-Nano), which will be the model for the app
  - Wrote `experimenting/06_fine_tuning/test_v1.py` to test the new model on `rugby2.mp4`: it loads the weights with `from_checkpoint`, takes the class numbers from `model.class_names`, and only analyses 1 frame of every 6 because Large is slow on my CPU
- **Results:**

  | | Frames | Time per frame |
  |---|---|---|
  | Labelling with Nano suggestions | 32 | ~1 min 26 s |
  | Labelling with Large suggestions | 88 | ~45 s |

  - Dataset `rugby3_v1`: train 96 images / 1981 boxes (34 balls), valid 24 images / 524 boxes (6 balls)
  - Training: about 40 minutes. The mAP went up fast in the first 16 epochs (0.01 → 0.46) and then almost stopped improving. The best was at epoch 28 and it stopped at epoch 38
  - Final scores on `valid`: mAP@50 0.73, mAP@50:95 0.47, precision 0.72, recall 0.78. These are almost only about players, because `valid` only has 6 balls
  - Test on `rugby2.mp4` (another match): ~700 ms per frame, players detected better than before (for example after the scrum), but the referee is confused with a player and the ball is never found (0%)
- **Problems:**
  - I was confused with `make_dataset.py`, so I wrote it in small steps and ran it after each one
  - The lists and counters were outside the function, so it crashed (`UnboundLocalError`) and `valid` would have had the train images too. They have to be created inside the function
  - Colab couldn't find the zip at first, the training needed `rfdetr[train,loggers]`, and `unzip` stopped asking if it should replace the files (`-o` fixes it)
  - In `test_v1.py` I left the old `while` loop inside the new one, so it read every frame, and wrote `%` instead of `&` when combining the conditions
  - The model doesn't work well on another match: the referee in `rugby3` wears pink and in `rugby2` orange, so it learnt the colour and not the role. The ball is very small in `rugby2` (4K made smaller) and there were only 34 balls in training
- **Decisions:**
  - Label one frame every 20 seconds to have more variety, and stop at halftime
  - Use Large only to make suggestions for labelling (offline), and Nano for the app
  - Take the class numbers from the model instead of writing them by hand
  - More different matches are more important now than more frames from the same match
- **Next:**
  - Test v1 on the second half of `rugby3` (frames it never saw from the same match) to know if it learnt the ball at all
  - Ask my professor for more matches (other referees, balls and cameras)
  - Try ideas for the small ball later: a bigger input resolution or cutting the image in pieces (tiling)
- **Commits:** 57c4d26, 2940e96, ed858d5 (experiment/rfdetr)
