"""School Club Members (ICT 10 Drill 2)."""

from pyscript import document, when, window

# Names already in the club
members = [
    "Alice Blue", "Anita Bath", "Billy Sparks", "Eileen Dover",
    "Ella Vator", "Francisco Portero", "Joe Kerr", "Juanito Lakarín",
    "Justin Case", "Ligaya Anonuevo", "Paige Turner",
    "Restituto Fruto", "Sheldon Cooper", "Tam Nguyen",
]

# Page elements used by the program
first_name_input = document.querySelector("#first-name")
last_name_input = document.querySelector("#last-name")
member_list = document.querySelector("#member-list")
total_label = document.querySelector("#total")


def display_members():
    """Show all members in alphabetical order with the total."""
    member_list.innerHTML = ""  # Clear the old list
    for member in sorted(members, key=str.lower):
        item = document.createElement("div")  # One row per member
        item.textContent = member
        member_list.appendChild(item)
    total_label.textContent = f"Total members: {len(members)}"


@when("submit", "#member-form")
def add_member(event):
    """Validate the form and add a new member."""
    event.preventDefault()  # Stop the page from reloading
    first_name = first_name_input.value.strip()
    last_name = last_name_input.value.strip()

    if not first_name or not last_name:
        window.alert("Please enter both the first and last name.")
        return

    full_name = f"{first_name} {last_name}"
    # Block duplicates, ignoring capital letters
    if full_name.lower() in [member.lower() for member in members]:
        window.alert("This member is already on the list!")
        return

    members.append(full_name)
    display_members()
    first_name_input.value = ""
    last_name_input.value = ""


display_members()
# Python is ready, so enable the button
document.querySelector("#submit-button").disabled = False
