# Website Blocker

A browser extension that lets you keep a personal list of websites and blocks them in your browser. You can add or remove sites and pause blocking at any time without losing your list.

- **Student:** Saniyabanu Imranmahammad Vaghela
- **SPU ID:** 2024008400
- **Project type:** Browser extension (Manifest V3)
- **Built with:** HTML, CSS, JavaScript and browser extension APIs

## Features

1. Add a website domain to your personal block list.
2. Validate entries and show the saved list in settings.
3. Pause or resume blocking without deleting the list.
4. Show a "This website is blocked" page with a button to go back.

## How to install

1. Download or copy the `website-blocker` folder to your computer.
2. Open your browser's extensions page: `chrome://extensions` (Chrome) or `edge://extensions` (Edge).
3. Turn on **Developer mode**.
4. Click **Load unpacked** and select the `website-blocker` folder.
5. The extension appears in your extensions list. Click the puzzle-piece icon in the toolbar and pin it if you want quick access.

When you install the extension, the browser shows a permission prompt saying it can read and change data on websites. This is needed so blocking can work on any site (see **Permissions** below).

## How to use

### Add a site

1. Open the settings page: go to `chrome://extensions`, click **Details** on Website Blocker, then **Extension options**.
2. Type a domain in the box, for example `youtube.com`.
3. Click **Add**. The site appears in the **Blocked sites** list.

### Remove a site

1. Open the settings page.
2. Click **Remove** next to the site you want to delete.

### Pause blocking

1. Click the extension icon to open the popup.
2. Click **Pause blocking**. The status changes to "Blocking is PAUSED" and all sites open normally. Your saved list is not deleted.

### Restore blocking

1. Click the extension icon.
2. Click **Turn blocking on**. The status changes to "Blocking is ON" and your listed sites are blocked again.

## Accepted domain formats

The extension cleans what you type and saves one domain per entry.

| You type | Saved as | Result |
|---|---|---|
| `youtube.com` | `youtube.com` | Accepted |
| `YouTube.com` | `youtube.com` | Accepted (converted to lowercase) |
| `www.youtube.com` | `youtube.com` | Accepted (`www.` removed) |
| `https://www.youtube.com/watch` | `youtube.com` | Accepted (protocol and path removed) |
| `example` | not saved | Rejected: not a complete domain |
| (blank) | not saved | Rejected: empty entry |
| `hello world` | not saved | Rejected: not a valid domain |

If you add a domain that is already in the list, it is not saved again and a message tells you it is already there.

## What is covered

- **Subdomains:** blocking a domain also blocks its subdomains. For example, blocking `youtube.com` also blocks `m.youtube.com`.
- **HTTP and HTTPS:** both are covered.
- **Pages blocked:** the main page of a site is blocked and replaced with the blocked notice.

## Invalid rules

If an entry is blank, malformed, or already saved, the extension does not save it and shows a message on the settings page explaining why. Your existing list is not changed.

## Permissions

| Permission | Why it is needed |
|---|---|
| `storage` | Saves your block list and the on/off setting in the browser. |
| `declarativeNetRequest` | Lets the extension block or redirect pages that match your list. |
| Host access (`<all_urls>`) | Allows blocking rules to apply to any website you list. |

## Limitations

- Browser-internal pages such as `chrome://`, `edge://` and the browser's extension store pages cannot be blocked.
- The block list works only in the browser and profile where the extension is installed. It is not synced between devices.
- The extension does not stop you from opening the settings page and removing a site or pausing blocking. It is a self-control tool, not a security lock.
- Rules apply to the main page of a site. They are not designed to block individual embedded resources.

## Privacy

- Your block list and settings stay in the browser's local extension storage.
- The extension does not collect your browsing history.
- Nothing is sent to any server. There is no sync feature in this version.

## Project files

| File | Purpose |
|---|---|
| `manifest.json` | Describes the extension and the permissions it needs. |
| `background.js` | Creates and updates the blocking rules from your saved list. |
| `popup.html` / `popup.js` | The popup with the pause and resume button. |
| `options.html` / `options.js` | The settings page to add and remove sites. |
| `blocked.html` | The page shown when a site is blocked. |
| `style.css` | Basic styling for the pages. |

## How it works

1. On the settings page, a typed entry is cleaned, validated, checked for duplicates, and saved to extension storage.
2. Whenever the list or the on/off setting changes, `background.js` removes the old rules and creates one new redirect rule for each listed site (only if blocking is enabled).
3. When you open a listed site, the browser redirects the page to `blocked.html`.

## Testing checklist

- [x] A valid domain is saved and appears in the list after reopening settings.
- [x] A listed domain is blocked while blocking is enabled.
- [x] A subdomain of a listed domain is also blocked.
- [x] An unlisted domain remains available.
- [x] Pausing blocking allows pages without deleting saved rules.
- [x] Invalid and duplicate entries receive clear feedback.
- [x] Removing a site makes it available again.
