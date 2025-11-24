# working with dictionaries
from pyscript import display

club_info = {
    "Name": "Martial Arts Club",
    "Description": "A club where students learn Martial Arts and create Courage and Discipline.",
    "Meeting Time": "Every Wednesday, 4:00 PM",
    "Location": "Room 204",
    "Club Moderator": "Mr. Cedric Bonzon",
    "Number of Members": 25
}
def display_club_info(info):
    print("----- Club Information -----")
    print("Name:", info["Name"])
    print("Description:", info["Description"])
    print("Meeting Time:", info["Meeting Time"])
    print("Location:", info["Location"])
    print("Club Moderator:", info["Club Moderator"])
    print("Number of Members:", info["Number of Members"]) 