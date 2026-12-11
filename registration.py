"""Core capacity rule, shared by the workshop registration application."""

# from messages import registration_confirmation
from messages import registration_confirmation


def register(workshop):
    if workshop["registered"] >= workshop["capacity"]:
        return "Workshop full. Registration is closed."
    workshop["registered"] += 1
<<<<<<< HEAD
    # return registration_confirmation(workshop)
=======
    return registration_confirmation(workshop)
>>>>>>> a465df00296ed0737cf9749cd70aef92ba23d37d
