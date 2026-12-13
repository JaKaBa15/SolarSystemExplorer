
"""
Solar System Explorer

Planetary data reference:
Wikipedia - Solar System
https://en.wikipedia.org/wiki/Solar_System

Programming references:
Python Classes:
https://docs.python.org/3/tutorial/classes.html

Python JSON:
https://docs.python.org/3/library/json.html

Python Unit Testing:
https://docs.python.org/3/library/unittest.html

Stack Overflow further reading:
https://stackoverflow.com/questions/tagged/python
https://stackoverflow.com/questions/tagged/python-json
https://stackoverflow.com/questions/tagged/python-unittest
"""

import json


class Planet:
    def __init__(self, name, mass, distance_from_sun, moons):
        self.name = name
        self.mass = mass
        self.distance_from_sun = distance_from_sun
        self.moons = moons

    def get_moon_count(self):
        return len(self.moons)

    def display_information(self):
        print("\n" + "=" * 40)
        print(f"Planet: {self.name}")
        print("=" * 40)
        print(f"Mass: {self.mass:.3e} kg")
        print(
            f"Distance from Sun: "
            f"{self.distance_from_sun:,.2f} million km"
        )
        print(
            f"Number of moons in this dataset: "
            f"{self.get_moon_count()}"
        )

        if self.moons:
            print("Moons:")
            for moon in self.moons:
                print(f" - {moon}")
        else:
            print("Moons: None recorded in this dataset")

        print("=" * 40)


class SolarSystem:
    def __init__(self, data_file="planets.json"):
        self.planets = []
        self.data_file = data_file
        self.load_data()

    def load_data(self):
        try:
            with open(self.data_file, "r", encoding="utf-8") as file:
                data = json.load(file)

            for item in data:
                planet = Planet(
                    item["name"],
                    item["mass"],
                    item["distance_from_sun"],
                    item["moons"]
                )

                self.planets.append(planet)

        except FileNotFoundError:
            print("Error: The planet data file could not be found.")

        except json.JSONDecodeError:
            print("Error: The planet data file contains invalid JSON.")

        except (KeyError, TypeError, ValueError) as error:
            print(f"Error loading planet data: {error}")

    def get_planet(self, name):
        name = name.strip().lower()

        for planet in self.planets:
            if planet.name.lower() == name:
                return planet

        return None

    def list_planets(self):
        return [planet.name for planet in self.planets]

    def planet_exists(self, name):
        return self.get_planet(name) is not None

    def get_moon_count(self, name):
        planet = self.get_planet(name)

        if planet is not None:
            return planet.get_moon_count()

        return None


class SolarSystemApp:
    def __init__(self):
        self.solar_system = SolarSystem()

    def display_menu(self):
        print("\n" + "=" * 40)
        print("       SOLAR SYSTEM EXPLORER")
        print("=" * 40)
        print("1. View all planets")
        print("2. Tell me everything about a planet")
        print("3. How massive is a planet?")
        print("4. How many moons does a planet have?")
        print("5. Check if a planet is in the list")
        print("6. Exit")
        print("=" * 40)

    def get_valid_menu_choice(self):
        while True:
            choice = input("Enter your choice (1-6): ").strip()

            if choice.isdigit():
                choice = int(choice)

                if 1 <= choice <= 6:
                    return choice

            print(
                "Invalid selection. "
                "Please enter a number between 1 and 6."
            )

    def get_valid_planet_name(self):
        while True:
            name = input("Enter the planet name: ").strip()

            if name == "":
                print("Planet name cannot be empty.")
                continue

            return name

    def view_all_planets(self):
        print("\nPlanets in our solar system:")

        for planet in self.solar_system.planets:
            print(f"- {planet.name}")

    def show_planet_information(self):
        name = self.get_valid_planet_name()
        planet = self.solar_system.get_planet(name)

        if planet:
            planet.display_information()
        else:
            print(f"{name.title()} is not in the planet list.")

    def show_planet_mass(self):
        name = self.get_valid_planet_name()
        planet = self.solar_system.get_planet(name)

        if planet:
            print(
                f"\n{planet.name} has a mass of "
                f"{planet.mass:.3e} kg."
            )
        else:
            print(f"{name.title()} is not in the planet list.")

    def show_moon_count(self):
        name = self.get_valid_planet_name()
        count = self.solar_system.get_moon_count(name)

        if count is not None:
            planet = self.solar_system.get_planet(name)

            print(
                f"\n{planet.name} has {count} moon(s) "
                f"recorded in this dataset."
            )
        else:
            print(f"{name.title()} is not in the planet list.")

    def check_planet(self):
        name = self.get_valid_planet_name()

        if self.solar_system.planet_exists(name):
            print(f"\n{name.title()} is included in the planet list.")
        else:
            print(f"\n{name.title()} is not included in the planet list.")

    def run(self):
        if not self.solar_system.planets:
            print(
                "No planet data is available. "
                "Please check planets.json."
            )
            return

        while True:
            self.display_menu()
            choice = self.get_valid_menu_choice()

            if choice == 1:
                self.view_all_planets()

            elif choice == 2:
                self.show_planet_information()

            elif choice == 3:
                self.show_planet_mass()

            elif choice == 4:
                self.show_moon_count()

            elif choice == 5:
                self.check_planet()

            elif choice == 6:
                print("Thank you for using Solar System Explorer!")
                break


if __name__ == "__main__":
    app = SolarSystemApp()
    app.run()
