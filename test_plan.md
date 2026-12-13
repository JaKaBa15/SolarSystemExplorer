
# Solar System Explorer - Test Plan

## 1. Purpose

The purpose of this test plan is to verify that the Solar System
Explorer application works correctly, returns accurate information,
handles user inputs correctly, and prevents invalid data from
causing the application to crash.

Testing will include normal inputs, invalid inputs, boundary cases
and automated unit testing.

## 2. Test Cases

| ID | Test Description | Test Input | Expected Result |
|----|----------------|------------|----------------|
| T01 | Display all planets | Menu option 1 | All eight planets are displayed |
| T02 | Search for Earth | Earth | Earth information is displayed correctly |
| T03 | Search using lowercase | earth | Earth is successfully found |
| T04 | Search using mixed case | eArTh | Earth is successfully found |
| T05 | Search using whitespace | " Earth " | Earth is successfully found |
| T06 | Search for unknown planet | Krypton | Planet not found message displayed |
| T07 | Check Pluto | Pluto | Pluto is not included in the list |
| T08 | Display Neptune mass | Neptune | Correct mass is displayed |
| T09 | Count Earth's moons | Earth | Moon count of 1 is displayed |
| T10 | Count Mars moons | Mars | Moon count of 2 is displayed |
| T11 | Search for empty name | Empty input | Input rejected and requested again |
| T12 | Invalid menu input | ABC | Validation message displayed |
| T13 | Menu number out of range | 9 | Validation message displayed |
| T14 | Menu number below range | 0 | Validation message displayed |
| T15 | Exit application | Menu option 6 | Application closes cleanly |
| T16 | Planet data loading | planets.json | Eight planets loaded successfully |
| T17 | Invalid planet moon count | Krypton | No moon count returned |
| T18 | Planet with no moons | Mercury | Moon count of 0 returned |

## 3. Automated Testing

The test_programme.py file uses Python's unittest framework
to automatically test the Planet and SolarSystem classes.

The automated tests check:

- Planet attributes
- Moon counts
- Planet data loading
- Planet searching
- Case-insensitive searching
- Whitespace handling
- Invalid planet searches
- Pluto exclusion
- Planet list contents

## 4. Test Environment

Testing will be performed using:

- Python 3
- Visual Studio Code
- unittest testing framework
- planets.json data file

## 5. Test Execution

Automated tests will be run using:

python -m unittest test_programme.py -v

## 6. Success Criteria

The program will be considered successful if:

- All eight planets are loaded correctly.
- Planet information is displayed correctly.
- Searches work regardless of capitalisation.
- Invalid inputs are handled appropriately.
- The program does not crash during normal use.
- Pluto is not included in the list of planets.
- All automated tests pass successfully.
