import json

def load_profiles():
    with open("data/profiles.json", "r") as file:
        return json.load(file)

def generate_message(profile):
    name = profile["name"]
    role = profile["role"]
    company = profile["company"]
    skills = ", ".join(profile["skills"])

    message = (
        f"Hi {name},\n\n"
        f"I came across your profile and noticed your role as a {role} at {company}. "
        f"Your experience with {skills} really stood out to me.\n\n"
        f"I’d love to connect and learn more about your work.\n\n"
        f"Best regards,\n"
        f"Roshini"
    )

    return message

def run_automation():
    profiles = load_profiles()

    for profile in profiles:
        print("=" * 50)
        print(generate_message(profile))
        print("=" * 50)

if __name__ == "__main__":
    run_automation()
