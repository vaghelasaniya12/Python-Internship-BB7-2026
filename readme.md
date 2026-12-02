# Website Blocker

## Student and project

- **Student:** Saniyabanu Imranmahammad Vaghela
- **SPU ID:** 2024008400
- **Project type:** Browser extension

1. Project Overview
Website Blocker is a browser extension that lets users maintain a personal list of websites they want blocked. When a user visits a listed website while blocking is enabled, the extension prevents the page from opening or redirects to a simple blocked notice. Users can add or remove sites and temporarily pause blocking without deleting their saved list.
Documentation note: The supplied project brief describes intended behaviour but does not specify the final browser, manifest version, exact APIs, source-code filenames, or implementation screenshots. Those details are marked as items to verify rather than assumed.

2. Statement
Users can lose focus by repeatedly visiting distracting websites during study or work. Website Blocker provides a simple way to control access to selected domains from the browser, while retaining the ability to pause the rules temporarily.

3. Objectives
- Add website domains to a personal block list.
- Validate entries and prevent duplicates.
- Display saved entries in settings.
- Block or redirect matching visits while blocking is enabled.
- Remove outdated or unwanted rules.
- Pause and resume enforcement without deleting the list.
- Explain blocked visits with a simple notice.
- Keep settings local to the browser in the first version.

4. | Feature | Description |
|---|---|
| Add website | Enter a domain/address, validate it, normalize it, and save it. |
| View list | Display saved domains in settings. |
| Remove website | Delete a selected rule and save the updated list. |
| Pause blocking | Turn off enforcement while preserving saved rules. |
| Resume blocking | Re-enable enforcement of the saved rules. |
| Block notice | Explain that the destination is on the block list and provide a safe way back. |

5. Technology Stack
Technology	Purpose
HTML	Structure for popup, settings, and blocked notice.
CSS	Layout and visual styling.
JavaScript	Validation, list management, enabled/paused state, and navigation/request handling.
Browser extension APIs	Store settings and block or redirect matching visits. Exact API and permissions depend on the target browser and manifest version.
Python 3	Not required for browser blocking; the extension does not execute Python as its blocking engine.
Python standard library (optional)	Could support a separate local import/export or normalization utility, but would not enforce browser blocking.

6. Domain Rules and Validation
Stored format
Store one normalized domain per entry, for example example.com.
Suggested accepted inputs
- example.com
- www.example.com
- https://example.com
- http://example.com/path — if URL input is accepted, reduce it to the domain before saving.
Invalid inputs
- Empty or whitespace-only input.
- example as a standalone incomplete domain.
- A malformed address that cannot be parsed as a valid domain.
Duplicate handling
Normalize the input before comparing it with saved entries. If the normalized domain already exists, do not save a second copy; show a clear message.
Subdomains and protocols
A useful default is to block the entered domain and its subdomains. For example, a rule for example.com should also match www.example.com and shop.example.com. The intended rule should cover both HTTP and HTTPS. Verify these behaviours against the actual matching implementation.

Domain matching should respect domain boundaries so that a rule for example.com does not accidentally match notexample.com.

7. System Workflows
  Add a site and block a visit
  1. Open extension settings.
  2. Enter a website domain or address.
  3. Validate the entry.
  4. If invalid, show a message and request a correction.
  5. If valid, normalize and save it.
  6. When a website is opened, check whether blocking is enabled and the domain matches a saved rule.
  7. Block or redirect a matching visit; otherwise allow it.
  Remove a site or pause blocking
  1. Open settings.
  2. Choose Remove site or Pause blocking.
  3. For removal, delete the selected rule.
  4. For pause, turn enforcement off without deleting rules.
  5. Save the updated settings and display the current status.
  6. Resume blocking later to reactivate the saved rules.

8. User Guide
  Installing
  The supplied brief does not identify the target browser or provide a packaged build. In a typical development setup:
  1. Ensure the extension folder contains its required manifest and all referenced files.
  2. Open the target browser's extension management/developer page.
  3. Use its supported option to load the unpacked extension folder.
  4. Review the permission prompt and grant only permissions needed for storage and blocking.
  Exact steps vary by browser and manifest version. Follow the target browser's current documentation.
  Adding a website
  1. Open the extension popup or settings.
  2. Enter a domain such as example.com.
  3. Submit/save the entry.
  4. Confirm it appears in the saved list.
  Removing a website
  1. Open settings.
  2. Find the domain in the list.
  3. Use its remove/delete control.
  4. Confirm it disappears.
  5. Test that this extension no longer blocks it, assuming no other rule matches.
  Pausing and resuming
  1. Open settings.
  2. Turn blocking off to pause enforcement.
  3. Confirm that the saved list remains unchanged.
  4. Turn blocking on to restore enforcement.
  Blocked notice
  The notice should explain that the website is on the user's block list and provide a safe way to return, such as navigating back. Exact design and wording     depend on the implementation.

9. Use Cases
- A student blocks distracting websites during a study session.
- A user blocks selected websites on a shared personal browser profile.
- A user temporarily pauses rules without losing the list.
- A user removes an outdated domain.

10. Expected Results
The completed extension should maintain valid domain rules, enforce them only while enabled, preserve them during a pause, and provide understandable feedback for invalid entries and blocked visits.

11. Conclusion
Website Blocker is intended to help users reduce online distractions through a user-controlled browser extension. Its core functions are adding domains, validating and displaying saved entries, removing rules, and pausing or restoring enforcement without losing settings. A local-storage-first approach keeps the initial version straightforward and avoids unnecessary collection of browsing data.
