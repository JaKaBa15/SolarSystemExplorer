
import unittest

from main import Planet, SolarSystem


class TestPlanet(unittest.TestCase):

    def setUp(self):
        self.earth = Planet(
            "Earth",
            5.9722e24,
            149.6,
            ["Moon"]
        )

    def test_planet_name(self):
        self.assertEqual(self.earth.name, "Earth")

    def test_planet_mass(self):
        self.assertEqual(self.earth.mass, 5.9722e24)

    def test_planet_distance(self):
        self.assertEqual(self.earth.distance_from_sun, 149.6)

    def test_moon_count(self):
        self.assertEqual(self.earth.get_moon_count(), 1)

    def test_planet_with_no_moons(self):
        mercury = Planet(
            "Mercury",
            3.3011e23,
            57.9,
            []
        )

        self.assertEqual(mercury.get_moon_count(), 0)


class TestSolarSystem(unittest.TestCase):

    def setUp(self):
        self.solar_system = SolarSystem("planets.json")

    def test_planet_data_loaded(self):
        self.assertEqual(len(self.solar_system.planets), 8)

    def test_earth_exists(self):
        self.assertTrue(
            self.solar_system.planet_exists("Earth")
        )

    def test_case_insensitive_search(self):
        self.assertTrue(
            self.solar_system.planet_exists("earth")
        )

    def test_search_with_whitespace(self):
        self.assertTrue(
            self.solar_system.planet_exists("  Earth  ")
        )

    def test_unknown_planet(self):
        self.assertFalse(
            self.solar_system.planet_exists("Krypton")
        )

    def test_pluto_not_in_list(self):
        self.assertFalse(
            self.solar_system.planet_exists("Pluto")
        )

    def test_neptune_mass(self):
        neptune = self.solar_system.get_planet("Neptune")

        self.assertIsNotNone(neptune)
        self.assertAlmostEqual(neptune.mass, 1.02413e26)

    def test_earth_moon_count(self):
        self.assertEqual(
            self.solar_system.get_moon_count("Earth"), 1
        )

    def test_mars_moon_count(self):
        self.assertEqual(
            self.solar_system.get_moon_count("Mars"), 2
        )

    def test_unknown_planet_moon_count(self):
        self.assertIsNone(
            self.solar_system.get_moon_count("Krypton")
        )

    def test_list_planets(self):
        planets = self.solar_system.list_planets()

        self.assertEqual(len(planets), 8)
        self.assertIn("Earth", planets)
        self.assertIn("Neptune", planets)

    def test_invalid_empty_search(self):
        self.assertIsNone(
            self.solar_system.get_planet("")
        )

    def test_planet_search_returns_object(self):
        planet = self.solar_system.get_planet("Saturn")

        self.assertIsInstance(planet, Planet)


if __name__ == "__main__":
    unittest.main(verbosity=2)
