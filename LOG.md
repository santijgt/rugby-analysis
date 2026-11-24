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