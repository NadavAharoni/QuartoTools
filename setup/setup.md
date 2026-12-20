# Setup: Quarto + Claude Code on Windows

What to install before our session. About 15 minutes, mostly waiting for downloads.
You already have Claude Code, so this covers the rest.

## What and why

| Tool | Why you need it |
|---|---|
| **Quarto** | Turns a Markdown file (`.qmd`) into a Word document, an HTML page or a slide deck. |
| **Python** | Claude writes small Python scripts that draw diagrams as SVG files. Python also runs the tools in this repo. |
| **Git for Windows** | Keeps a history of your files, so you can undo anything. Claude Code on Windows also uses the Git Bash shell it brings. |
| **Visual Studio Code** (optional) | A comfortable place to look at your files and to open a terminal. |
| **QuartoTools** (this repo) | Rendering with Hebrew and right-to-left handled correctly, plus the example documents and decks. |

## Option A: one script (recommended)

The script is a plain list of sections, one per tool. Each installs its tool with `winget` unless it is already there. If something fails, open [setup.ps1](setup.ps1) and paste just that section into PowerShell.

1. Open **PowerShell** (Start menu, type "PowerShell").
2. Run:

   ```powershell
   cd $HOME\Downloads
   Invoke-WebRequest https://raw.githubusercontent.com/NadavAharoni/QuartoTools/main/setup/setup.ps1 -OutFile setup.ps1
   powershell -ExecutionPolicy Bypass -File .\setup.ps1
   ```

3. Accept any Windows prompts ("Do you want to allow this app to make changes?" - yes).
4. **Close PowerShell and open a new one.** Installers change PATH, and only new windows see it.
5. Check the [verification](#check-that-it-worked) section below.

Do not want VS Code? Delete its section from `setup.ps1` before running it.

## Option B: by hand

If `winget` does not work, download and run each installer with default options, except where noted.

1. **Git for Windows**: <https://git-scm.com/download/win>
2. **Python**: <https://www.python.org/downloads/windows/> (3.12 or newer). **Tick "Add python.exe to PATH"** on the first screen of the installer. This is the one step people miss.
3. **Quarto**: <https://quarto.org/docs/get-started/>
4. **Visual Studio Code** (optional): <https://code.visualstudio.com/>
5. In a new PowerShell window:

   ```powershell
   python -m pip install pillow
   mkdir $HOME\dev
   cd $HOME\dev
   git clone https://github.com/NadavAharoni/QuartoTools.git
   ```

## Check that it worked

Open a **new** PowerShell window and run these. Each should print a version number.

```powershell
git --version
python --version
quarto --version
claude --version
```

Then render the example deck:

```powershell
cd $HOME\dev\QuartoTools
python render.py example\slides_demo.qmd --to revealjs
```

An HTML file should appear next to it. Open it in a browser. If it does, everything works.

## Terminal: PowerShell or Bash?

Either works. For now, **stay with PowerShell**, the Windows default. Claude Code runs its own commands in Git Bash behind the scenes whichever you pick, so you will not notice the difference. Bash is a matter of taste, and can wait.

In VS Code, open a terminal with ``Ctrl+` `` (the backtick key). It opens in your project folder.

## Troubleshooting

- **"python is not recognized"**: Python was installed without "Add to PATH", or the window is old. Open a new window first. If it still fails, rerun the Python installer, choose *Modify*, and tick the PATH option. Note that Windows has a stub `python` that opens the Store; if that happens, the real install is missing.
- **"quarto is not recognized"**: open a new window. Still failing: sign out of Windows and back in.
- **The script is blocked**: use the `-ExecutionPolicy Bypass` form of the command exactly as written above.
- **winget not found**: open the Microsoft Store, update "App Installer", then retry. Or use Option B.
- **A tool is still missing**: run `winget list --id <id>` (for example `Posit.Quarto`) to see whether it was installed, and run its install line again if not.

## Where to start

Create a new folder for your first document, for example `C:\Users\<you>\dev\my-first-deck`, open it in VS Code, and start `claude` in the terminal. In the session we will ask Claude to write the slides and the diagrams there, using the tools in `QuartoTools` for rendering.
