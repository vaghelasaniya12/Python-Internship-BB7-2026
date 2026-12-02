
# Website Blocker

## Student and Project Details

- **Student:** Saniyabanu Imranmahammad Vaghela
- **SPU ID:** 2024008400
- **Project Type:** Browser Extension

---

## 1. Project Overview

Website Blocker is a browser extension that lets users maintain a personal list of websites they want blocked. When a user visits a listed website while blocking is enabled, the extension prevents the page from opening or redirects to a simple blocked notice.

Users can add or remove websites and temporarily pause blocking without deleting their saved list.

**Documentation Note:** The supplied project brief describes the intended behaviour but does not specify the final browser, manifest version, exact APIs, source-code filenames, or implementation screenshots. Those details are marked as items to verify rather than assumed.

## 2. Problem Statement

Users can lose focus by repeatedly visiting distracting websites during study or work.

Website Blocker provides a simple way to control access to selected domains from the browser, while retaining the ability to pause the rules temporarily.

## 3. Objectives

- Add website domains to a personal block list.
- Validate entries and prevent duplicates.
- Display saved entries in settings.
- Block or redirect matching visits while blocking is enabled.
- Remove outdated or unwanted rules.
- Pause and resume enforcement without deleting the list.
- Explain blocked visits with a simple notice.
- Keep settings local to the browser in the first version.

## 4. Main Features

| Feature | Description |
|---|---|
| Add Website | Enter a domain/address, validate it, normalize it, and save it. |
| View List | Display saved domains in settings. |
| Remove Website | Delete a selected rule and save the updated list. |
| Pause Blocking | Turn off enforcement while preserving saved rules. |
| Resume Blocking | Re-enable enforcement of the saved rules. |
| Block Notice | Explain that the destination is on the block list and provide a safe way back. |

## 5. Technology Stack

| Technology | Purpose |
|---|---|
| HTML | Structure for popup, settings, and blocked notice. |
| CSS | Layout and visual styling. |
| JavaScript | Validation, list management, enabled/paused state, and navigation/request handling. |
| Browser Extension APIs | Store settings and block or redirect matching visits. Exact API and permissions depend on the target browser and manifest version. |
| Python 3 | Not required for browser blocking; the extension does not execute Python as its blocking engine. |
| Python Standard Library (Optional) | Could support a separate local import/export or normalization utility, but would not enforce browser blocking. |

## 6. Domain Rules and Validation

### 6.1 Stored Format

Store one normalized domain per entry.

Example:

`example.com`

### 6.2 Suggested Accepted Inputs

- `example.com`
- `www.example.com`
- `https://example.com`
- `http://example.com/path` — if URL input is accepted, reduce it to the domain before saving.

### 6.3 Invalid Inputs

- Empty or whitespace-only input.
- `example` as a standalone incomplete domain.
- A malformed address that cannot be parsed as a valid domain.

### 6.4 Duplicate Handling

Normalize the input before comparing it with saved entries.

If the normalized domain already exists, do not save a second copy. Instead, show a clear message to the user.

### 6.5 Subdomains and Protocols

A useful default is to block the entered domain and its subdomains.

For example, a rule for `example.com` should also match:

- `www.example.com`
- `shop.example.com`

The intended rule should cover both HTTP and HTTPS. Verify these behaviours against the actual matching implementation.

Domain matching should respect domain boundaries so that a rule for `example.com` does not accidentally match `notexample.com`.

## 7. System Workflows

### 7.1 Add a Site and Block a Visit

1. Open extension settings.
2. Enter a website domain or address.
3. Validate the entry.
4. If invalid, show a message and request a correction.
5. If valid, normalize and save it.
6. When a website is opened, check whether blocking is enabled and the domain matches a saved rule.
7. Block or redirect a matching visit; otherwise allow it.

### 7.2 Remove a Site or Pause Blocking

1. Open settings.
2. Choose **Remove Site** or **Pause Blocking**.
3. For removal, delete the selected rule.
4. For pause, turn enforcement off without deleting rules.
5. Save the updated settings and display the current status.
6. Resume blocking later to reactivate the saved rules.

## 8. User Guide

### 8.1 Installing

The supplied brief does not identify the target browser or provide a packaged build.

In a typical development setup:

1. Ensure the extension folder contains its required manifest and all referenced files.
2. Open the target browser's extension management/developer page.
3. Use its supported option to load the unpacked extension folder.
4. Review the permission prompt and grant only permissions needed for storage and blocking.

Exact steps vary by browser and manifest version. Follow the target browser's current documentation.

### 8.2 Adding a Website

1. Open the extension popup or settings.
2. Enter a domain such as `example.com`.
3. Submit/save the entry.
4. Confirm it appears in the saved list.

### 8.3 Removing a Website

1. Open settings.
2. Find the domain in the list.
3. Use its remove/delete control.
4. Confirm it disappears.
5. Test that this extension no longer blocks it, assuming no other rule matches.

### 8.4 Pausing and Resuming

1. Open settings.
2. Turn blocking off to pause enforcement.
3. Confirm that the saved list remains unchanged.
4. Turn blocking on to restore enforcement.

### 8.5 Blocked Notice

The notice should explain that the website is on the user's block list and provide a safe way to return, such as navigating back.

Exact design and wording depend on the implementation.

## 9. Use Cases

- A student blocks distracting websites during a study session.
- A user blocks selected websites on a shared personal browser profile.
- A user temporarily pauses rules without losing the list.
- A user removes an outdated domain.

## 10. Expected Results

The completed extension should maintain valid domain rules, enforce them only while enabled, preserve them during a pause, and provide understandable feedback for invalid entries and blocked visits.

## 11. Conclusion

Website Blocker is intended to help users reduce online distractions through a user-controlled browser extension.

Its core functions are:

- Adding domains.
- Validating and displaying saved entries.
- Removing rules.
- Pausing or restoring enforcement without losing settings.

A local-storage-first approach keeps the initial version straightforward and avoids unnecessary collection of browsing data.


---

## 12. References and Learning Resources

The following resources were used as technical references and learning materials for understanding browser extension development, website blocking, web technologies, browser APIs, and programming concepts.

### 12.1 Official Documentation

1. **Chrome Extensions Documentation**  
   https://developer.chrome.com/docs/extensions/reference/

2. **Chrome Storage API**  
   https://developer.chrome.com/docs/extensions/reference/api/storage/

3. **Chrome Declarative Net Request API**  
   https://developer.chrome.com/docs/extensions/reference/api/declarativeNetRequest/

4. **Chrome Extension Permissions**  
   https://developer.chrome.com/docs/extensions/develop/concepts/declare-permissions/

5. **Mozilla WebExtensions Documentation**  
   https://developer.mozilla.org/en-US/docs/Mozilla/Add-ons/WebExtensions

6. **HTML Documentation – MDN**  
   https://developer.mozilla.org/en-US/docs/Web/HTML

7. **CSS Documentation – MDN**  
   https://developer.mozilla.org/en-US/docs/Web/CSS

8. **JavaScript Documentation – MDN**  
   https://developer.mozilla.org/en-US/docs/Web/JavaScript

9. **Python Official Documentation**  
   https://docs.python.org/3/

### 12.2 YouTube Video References

1. **How to Build Your Own Chrome Extension and Customize Your Web Experience – Chrome for Developers**  
   https://www.youtube.com/watch?v=wpGhIoGiDok

2. **Chrome Extension Development Tutorials**  
   https://www.youtube.com/results?search_query=chrome+extension+development+manifest+v3

3. **Website Blocker Chrome Extension Tutorials**  
   https://www.youtube.com/results?search_query=website+blocker+chrome+extension+javascript

4. **JavaScript for Beginners – freeCodeCamp**  
   https://www.youtube.com/results?search_query=freecodecamp+javascript+full+course

### 12.3 Learning Resources

- **W3Schools HTML:** https://www.w3schools.com/html/
- **W3Schools CSS:** https://www.w3schools.com/css/
- **W3Schools JavaScript:** https://www.w3schools.com/js/
- **GeeksforGeeks:** https://www.geeksforgeeks.org/
- **freeCodeCamp:** https://www.freecodecamp.org/

### 12.4 Project Reference

- **Project Name:** Website Blocker
- **Project Type:** Browser Extension
- **Student:** Saniyabanu Imranmahammad Vaghela
- **SPU ID:** 2024008400

### 12.5 Reference Note

These resources provide technical information and learning guidance related to browser extensions, HTML, CSS, JavaScript, Python, browser storage, and website blocking.

The references are included for educational and technical documentation purposes. Not every listed resource necessarily represents a direct dependency or source of code used in the project.
