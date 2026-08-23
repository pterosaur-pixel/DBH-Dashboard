from nicegui import ui
import json
from pathlib import Path
import shutil

climbers = {}

if Path("save_data.json").exists():
	file_name = "save_data.json"
else:
	file_name = "2026.json"

with open (file_name, "r") as file:
	data = json.load(file)
	climbers = data["climbers"]

n_rows = 0
t_climbs = 0
for climber in climbers:
	climbs = climber["climbs"]
	t_climbs += len(climbs)
	if len(climbs) > n_rows:
		n_rows = len(climbs)


with ui.row().classes("w-full justify-center items-center"):
	ui.image("./DBHLogo-M.png").props("fit=scale-down").classes("w-30 h-30")
	ui.label("Donkey Butt Heck 2026").classes("text-5xl font-bold w-100 text-center")
	ui.image("./DBHLogo.png").props("fit=scale-down").classes("w-30 h-30")

sliderT = ui.slider(min=0, max=1, value=0)
sliderT.visible = False
ui.linear_progress(show_value = False, size="35px", color="#778899").bind_value_from(sliderT, "value").classes("w-full")

def is_last_climber(climber):
	return climber == climbers[-1]

with ui.row().style("gap: 6.5rem"):
	ui.space()
	for climber in climbers:
		label = ui.label(climber["name"])
		if not is_last_climber(climber):
			label.classes("w-74")

totals = []

with ui.row().style("gap: 6.5rem"):
	ui.space()
	for climber in climbers:
		total = ui.label("0/" + str(len(climber["climbs"])))
		if not is_last_climber(climber):
			total.classes("w-74.5")
		totals.append(total)

sliders = []

for climber in climbers:
	slider = ui.slider(min=0, max=1, value = 0)
	slider.visible = False
	sliders.append(slider)

with ui.row().style("gap: 4.5rem"):
	counter = 0
	for climber in climbers:
		ui.linear_progress(show_value = False, size="20px", color="#778899").bind_value_from(sliders[counter], "value").classes("w-64")
		if not is_last_climber(climber):
			ui.space()
		counter += 1

def update(list, i, event, per):
	list[i]["done"] = event.value
	score = sum(1 for x in list if x["done"])
	sliders[per].value = score/len(list)
	sub_score = 0
	for climber in climbers:
		climbs = climber["climbs"]
		sub_score += sum(1 for x in climbs if x["done"])
	sliderT.value = sub_score/t_climbs
	totals[per].text = str(score) + "/" + str(len(list))
	if Path("save_data.json").exists():
		shutil.copy("save_data.json", "save_data_bake.json")
	with open("save_data.json", "w") as file:
		json.dump(data, file, indent = 4)

def climb_to_ui(climber, i, per):
	list = climber["climbs"]
	if i >= len(list):
		ui.label("").classes("w-92")
	else:
		if is_last_climber(climber):
			checkbox = ui.checkbox("Lane: " + str(list[i]["lane"]) + " | Grade: " + list[i]["grade"], on_change= lambda event: update(list, i, event, per))
		else:
			checkbox = ui.checkbox("Lane: " + str(list[i]["lane"]) + " | Grade: " + list[i]["grade"], on_change= lambda event: update(list, i, event, per)).classes("w-92")
		checkbox.value = list[i]["done"]

for i in range(0, n_rows):
	with ui.row().style("gap: 2rem"):
		ui.space()
		counter = 0
		for climber in climbers:
			climb_to_ui(climber, i, counter)
			counter += 1
ui.run()
