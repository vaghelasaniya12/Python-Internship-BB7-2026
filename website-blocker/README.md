# Block List Manager (Python)

## Student and project

- **Student:** Saniyabanu Imranmahammad Vaghela
- **SPU ID:** 2024008400
- **Project type:** Python command-line program (companion to the Website Blocker browser extension)

## Project purpose

The Website Blocker browser extension lets a user maintain a list of websites they want blocked in their browser. When the browser visits a listed website, the extension prevents the page from opening or redirects to a simple blocked notice. The user can add or remove sites and temporarily turn blocking off.

A browser extension cannot run Python code, so this project is a separate Python utility that supports it. Block List Manager helps the user create and maintain the block list: it cleans and validates domains, removes duplicates, saves the list to a file, and imports or exports the list as a plain text file. It does **not** block any website by itself.

## Features

- Add a website domain to a personal block list.
- Clean what the user types, so `https://www.YouTube.com/watch` is saved as `youtube.com`.
- Reject blank, malformed and duplicate entries with a clear message.
- Remove a site from the list by its number.
- Save the list to a JSON file, so it is kept after the program is closed.
- Export the list to a text file (one domain per line).
- Import a text file of domains and add the valid, new ones.

## Requirements

- Python 3.
- No extra packages are needed. The program uses only the Python standard library (`json` and `re`).

## How to run

1. Download or clone the project and open the project folder in a terminal.
2. Optional: create and activate a virtual environment.

   ```
   python -m venv .venv
   .venv\Scripts\activate
   ```

   On Mac or Linux, activate it with `source .venv/bin/activate`.

3. Start the program:

   ```
   python main.py
   ```

## How to use

The program shows a menu. Type the number of an option and press Enter.

| Option | What it does |
|---|---|
| 1. Add a site | Asks for a website, cleans it, checks it, and saves it if it is valid and not already in the list. |
| 2. Remove a site | Shows the numbered list and removes the site whose number you type. |
| 3. Show the list | Prints all saved sites with numbers. |
| 4. Export the list | Writes the list to a text file. Press Enter to use the default name `blocklist_export.txt`. |
| 5. Import a list | Reads a text file and adds its valid, new domains. Shows how many were added, skipped as duplicates and skipped as invalid. |
| 6. Quit | Ends the program. |

## Accepted domain formats

One normalized domain is stored per entry, in lowercase, without `http://`, `https://`, `www.` or any path.

| You type | Saved as | Result |
|---|---|---|
| `youtube.com` | `youtube.com` | Accepted |
| `YouTube.com` | `youtube.com` | Accepted (converted to lowercase) |
| `www.youtube.com` | `youtube.com` | Accepted (`www.` removed) |
| `https://www.youtube.com/watch` | `youtube.com` | Accepted (protocol and path removed) |
| `example` | not saved | Rejected: not a complete domain |
| (blank) | not saved | Rejected: empty entry |
| `hello world` | not saved | Rejected: not a valid domain |

If a domain is already in the list, it is not saved again and a message tells the user.

## Import file format

- A plain text file with one domain per line.
- Each line is cleaned in the same way as a typed entry, so lines such as `https://www.Instagram.com/explore` are accepted.
- Blank lines are ignored.
- Invalid lines and duplicates are skipped and counted in the summary shown after the import.
- If the file name does not exist, the program shows "File not found" and the list stays unchanged.

Example:

```
youtube.com
https://www.Instagram.com/explore
facebook.com
example
reddit.com
```

In this example `example` is skipped as invalid and the other four are added.

## Safety and privacy

- The program only reads and writes its own files: `blocklist.json` and the export or import text files you name.
- It does not change system files, such as the hosts file, and it does not need administrator rights.
- It does not block anything on the computer. It only manages a list.
- The list stays on the user's computer. Nothing is sent over the internet, and no browsing history is collected.

## Project files

| File | Purpose |
|---|---|
| `main.py` | The whole program: domain cleaning and validation, saving and loading, and the menu. |
| `blocklist.json` | The saved list. Created automatically when a site is added, and not uploaded to GitHub. |
| `blocklist_export.txt` | Created when the list is exported. Not uploaded to GitHub. |
| `.gitignore` | Keeps personal data, test files and the virtual environment out of GitHub. |

## How it works

1. `normalize_domain` trims spaces, converts to lowercase, removes `https://`, `http://` and `www.`, and keeps only the part before the first `/`.
2. `is_valid_domain` checks the result with a regular expression. It must have at least one dot and an ending of two or more letters.
3. `load_sites` and `save_sites` read and write the list as JSON. If the file is missing or damaged, an empty list is used.
4. The menu in `main()` repeats until the user chooses Quit.

## Testing checklist

- [x] A valid domain is saved and still appears after the program is restarted.
- [x] Typed text is cleaned (case, `https://`, `www.`, path).
- [x] Blank and invalid entries show a clear message and are not saved.
- [x] Duplicate entries show a clear message and are not saved.
- [x] Removing with an invalid number shows "Invalid number."
- [x] Export creates a text file with one domain per line.
- [x] Import adds valid new domains and reports duplicates and invalid lines.
- [x] Importing a file that does not exist shows "File not found."
- [x] An invalid menu choice shows a message and the menu appears again.
