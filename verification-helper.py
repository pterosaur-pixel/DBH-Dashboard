#!/usr/bin/python

import json

with open("2026.json", "r") as file:
	data = json.load(file)
	climbers = data["climbers"]

all_climbs = []
for climber in climbers:
    all_climbs += climber["climbs"]

all_climbs.sort(key = lambda x: x["lane"])

last_lane = 0
for climb in all_climbs:
    lane = climb["lane"]
    grade = climb["grade"]
    if last_lane != lane:
        print()
        print("lane " + str(lane) + "\t" + grade)
    else:
        print("\t" + grade)
    last_lane = lane
