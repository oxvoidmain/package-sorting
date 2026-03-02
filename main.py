def sort(width, height, length, mass):
    """
    Dispatch a package to the correct stack based on volume and mass.

    Parameters:
    width (float): in cm
    height (float): in cm
    length (float): in cm
    mass (float): in kg

    Returns:
    str: "STANDARD", "SPECIAL", or "REJECTED"
    """

    # Basic validation (optional but good practice)
    if width <= 0 or height <= 0 or length <= 0 or mass <= 0:
        raise ValueError("All dimensions and mass must be positive numbers.")

    volume = width * height * length

    bulky = (
        volume >= 1_000_000 or
        width >= 150 or
        height >= 150 or
        length >= 150
    )

    heavy = mass >= 20

    if bulky and heavy:
        return "REJECTED"
    elif bulky or heavy:
        return "SPECIAL"
    else:
        return "STANDARD"