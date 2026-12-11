"""Core capacity rule, shared by the workshop registration application."""

# from messages import registration_confirmation
from messages import registration_confirmation


def register(workshop):
    if workshop["registered"] >= workshop["capacity"]:
        return "Workshop full. Registration is closed."
    workshop["registered"] += 1

    return registration_confirmation(workshop)

