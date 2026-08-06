import random

subjects = [
    "Scientists",
    "Government",
    "AI Robot",
    "NASA",
    "Students",
    "A Cat"
]

verbs = [
    "discovers",
    "announces",
    "creates",
    "reveals",
    "launches",
    "builds"
]

objects = [
    "an invisible pizza",
    "a flying bicycle",
    "a time machine",
    "an alien smartphone",
    "a giant banana",
    "a robot teacher"
]

places = [
    "on Mars",
    "in India",
    "under the sea",
    "inside a volcano",
    "at IIT",
    "in Antarctica"
]

print("📰 Welcome to the Fake News Headline Generator!")

while True:
    # Generate a headline
    headline = (
        f"{random.choice(subjects)} "
        f"{random.choice(verbs)} "
        f"{random.choice(objects)} "
        f"{random.choice(places)}"
    )

    print("\nGenerated Headline:")
    print("👉", headline)

    # Ask user what to do next
    choice = input("\nDo you want to generate another headline? (yes/no): ").strip().lower()

    if choice in ["no", "n"]:
        print("\n👋 Thank you for using the Fake News Headline Generator!")
        break
    elif choice not in ["yes", "y"]:
        print("\n Invalid input. Please enter 'yes' or 'no'.")