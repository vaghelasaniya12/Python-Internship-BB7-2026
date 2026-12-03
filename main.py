import json
import re

def normalize_domain(text):
    domain = text.strip().lower()

    for prefix in ("https://", "http://", "www."):
        if domain.startswith(prefix):
            domain = domain[len(prefix):]

    domain = domain.split("/")[0]
    return domain


def is_valid_domain(domain):
    pattern = r"^([a-z0-9-]+\.)+[a-z]{2,}$"
    return re.match(pattern, domain) is not None

FILE_NAME = "blocklist.json"


def load_sites():
    try:
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        return []


def save_sites(sites):
    with open(FILE_NAME, "w") as file:
        json.dump(sites, file, indent=2)

def add_site(sites):
    text = input("Enter a website (for example youtube.com): ")
    domain = normalize_domain(text)

    if not is_valid_domain(domain):
        print("Invalid domain. Please enter something like example.com")
        return

    if domain in sites:
        print(domain + " is already in the list.")
        return

    sites.append(domain)
    save_sites(sites)
    print(domain + " added.")


def remove_site(sites):
    if not sites:
        print("The list is empty.")
        return

    show_sites(sites)
    text = input("Enter the number to remove: ")

    if not text.isdigit() or not (1 <= int(text) <= len(sites)):
        print("Invalid number.")
        return

    removed = sites.pop(int(text) - 1)
    save_sites(sites)
    print(removed + " removed.")


def show_sites(sites):
    if not sites:
        print("No blocked sites yet.")
        return

    print("Blocked sites:")
    for number, site in enumerate(sites, start=1):
        print(str(number) + ". " + site)

def export_sites(sites):
    if not sites:
        print("The list is empty. Nothing to export.")
        return

    name = input("File name to export to (press Enter for blocklist_export.txt): ").strip()
    if name == "":
        name = "blocklist_export.txt"

    with open(name, "w", encoding="utf-8") as file:
        for site in sites:
            file.write(site + "\n")

    print(str(len(sites)) + " sites exported to " + name)


def import_sites(sites):
    name = input("File name to import from: ").strip()

    try:
        with open(name, "r", encoding="utf-8") as file:
            lines = file.readlines()
    except FileNotFoundError:
        print("File not found: " + name)
        return

    added = 0
    duplicates = 0
    invalid = 0

    for line in lines:
        domain = normalize_domain(line)

        if domain == "":
            continue
        if not is_valid_domain(domain):
            invalid += 1
        elif domain in sites:
            duplicates += 1
        else:
            sites.append(domain)
            added += 1

    save_sites(sites)
    print("Added: " + str(added))
    print("Duplicates skipped: " + str(duplicates))
    print("Invalid skipped: " + str(invalid))


def main():
    sites = load_sites()

    while True:
        print()
        print("=== Block List Manager ===")
        print("1. Add a site")
        print("2. Remove a site")
        print("3. Show the list")
        print("4. Export the list")
        print("5. Import a list")
        print("6. Quit")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            add_site(sites)
        elif choice == "2":
            remove_site(sites)
        elif choice == "3":
            show_sites(sites)
        elif choice == "4":
            export_sites(sites)
        elif choice == "5":
            import_sites(sites)
        elif choice == "6":
            print("Goodbye!")
            break
        else:
            print("Please choose a number from 1 to 6.")
            

if __name__ == "__main__":
    main()