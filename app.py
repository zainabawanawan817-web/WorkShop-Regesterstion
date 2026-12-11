"""Small command-line application for the Lab 2 Git exercise."""

import json
from pathlib import Path

from catalog import format_workshop
from registration import register


def main():
    workshops = json.loads(
        Path(__file__).with_name("workshops.json").read_text(encoding="utf-8")
    )
    print("University Workshop Registration")
    print("Practice data: registrations reset when the program restarts.")
    while True:
        print("\nAvailable workshops:")
        for workshop in workshops:
            print(format_workshop(workshop))
        choice = input("Enter a workshop number to register, or q to quit: ").strip()
        if choice == "q":
            print("Goodbye.")
            break
        workshop = next((w for w in workshops if str(w["id"]) == choice), None)
        if workshop is None:
            print("Invalid choice. Enter a listed workshop number.")
            continue
        print(register(workshop))


if __name__ == "__main__":
    main()
