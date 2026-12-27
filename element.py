"""Non-metal element checker (ICT 10 Skills Test)."""

from pyscript import document, when

# Key: symbol -> Value: (element name, atomic number, atomic mass)
NON_METALS = {
    "H": ("Hydrogen", 1, 1.008),
    "He": ("Helium", 2, 4.0026),
    "C": ("Carbon", 6, 12.011),
    "N": ("Nitrogen", 7, 14.007),
    "O": ("Oxygen", 8, 15.999),
    "F": ("Fluorine", 9, 18.998),
    "Ne": ("Neon", 10, 20.180),
    "P": ("Phosphorus", 15, 30.974),
    "S": ("Sulfur", 16, 32.06),
    "Cl": ("Chlorine", 17, 35.45),
    "Ar": ("Argon", 18, 39.948),
    "Se": ("Selenium", 34, 78.971),
    "Br": ("Bromine", 35, 79.904),
    "Kr": ("Krypton", 36, 83.798),
    "I": ("Iodine", 53, 126.90),
    "Xe": ("Xenon", 54, 131.29),
    "Rn": ("Radon", 86, 222),
}


@when("click", "#element-button")
def element_checker(event):
    """Look up the typed symbol and show its details."""
    result_area = document.querySelector("#result")
    # strip() removes spaces and title() fixes capitals (cl -> Cl)
    symbol = document.querySelector("#element-name").value.strip().title()

    if symbol not in NON_METALS:
        result_area.innerText = "That symbol is not in the non-metals list."
        return

    name, number, mass = NON_METALS[symbol]
    labels = ("Symbol", "Element", "Atomic Number", "Atomic Mass")
    values = (symbol, name, number, mass)
    # Build one row for each detail
    result_area.innerHTML = "".join(
        f'<div class="row"><span>{label}</span><strong>{value}</strong></div>'
        for label, value in zip(labels, values)
    )


# Python is ready, so enable the button
document.querySelector("#element-button").disabled = False
