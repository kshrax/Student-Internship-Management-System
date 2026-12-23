
from storage import load_data, save_data


# Register an internship
def register_internship():

    print("\n--- Internship Registration ---")

    internship_id = input("Enter Internship ID: ").strip()

    internships = load_data("internships.json")

    for internship in internships:

        if internship["id"] == internship_id:
            print("Internship ID already exists!")
            return

    title = input("Enter Internship Title: ").strip()
    company = input("Enter Company Name: ").strip()
    duration = input("Enter Duration: ").strip()

    if not internship_id or not title or not company or not duration:
        print("All fields are required!")
        return

    internship = {
        "id": internship_id,
        "title": title,
        "company": company,
        "duration": duration
    }

    internships.append(internship)

    save_data("internships.json", internships)

    print("Internship registered successfully!")


# View internships
def view_internships():

    internships = load_data("internships.json")

    print("\n--- Available Internships ---")

    if len(internships) == 0:
        print("No internships available!")
        return

    for internship in internships:

        print("----------------------")
        print("ID:", internship["id"])
        print("Title:", internship["title"])
        print("Company:", internship["company"])
        print("Duration:", internship["duration"])
