"""ICT Club candidate verification system (ICT 10 Seatwork #1)."""

from pyscript import document, when

# Club members, stored in Title Case to match the cleaned input
CLUB_MEMBERS = [
    "Carlo Villanueva",
    "Denise Bautista",
    "Rafael Aquino",
    "Katrina Navarro",
    "Gabriel Ramos",
    "Isabel Castillo",
    "Nathan Flores",
    "Chloe Domingo",
]


def get_inputs():
    """Read the first and last name typed by the user."""
    first_name = document.querySelector("#first-name").value.strip()
    last_name = document.querySelector("#last-name").value.strip()
    return first_name, last_name


def build_full_name(first_name, last_name):
    """Combine both names into one cleaned, Title Case full name."""
    return " ".join(f"{first_name} {last_name}".split()).title()


def get_message(full_name):
    """Pick the message that matches the membership result."""
    if full_name in CLUB_MEMBERS:
        return (f"Congratulations {full_name}! "
                "You are now part of the ICT club.")
    return f"Sorry {full_name}, your name is not on the list."


def display_result(message):
    """Show the message in the result area."""
    document.querySelector("#result").innerText = message


@when("click", "#check-button")
def handle_click(event):
    """Respond to the button click."""
    first_name, last_name = get_inputs()
    # Both names are required
    if not first_name or not last_name:
        display_result("Please enter both your first and last name.")
        return
    display_result(get_message(build_full_name(first_name, last_name)))


# Python is ready, so enable the button
document.querySelector("#check-button").disabled = False
