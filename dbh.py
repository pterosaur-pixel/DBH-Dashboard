from nicegui import ui
import json


climbs = {}
with open ("2026.json", "r") as file:
	climbs = json.load(file)

n_rows = 16

with ui.row().classes("w-full justify-center items-center"):
	ui.image("./DBHLogo-M.png").props("fit=scale-down").classes("w-30 h-30")
	ui.label("Donkey Butt Heck 2026").classes("text-5xl font-bold w-100 text-center")
	ui.image("./DBHLogo.png").props("fit=scale-down").classes("w-30 h-30")

sliderT = ui.slider(min=0, max=1, step=1/58, value=0)
sliderT.visible = False
ui.linear_progress(show_value = False, size="35px", color="#778899").bind_value_from(sliderT, "value").classes("w-full")
with ui.row().style("gap: 6.5rem"):
	ui.space()
	ui.label("Edie").classes("w-74")
	ui.label("Chris").classes("w-74")
	ui.label("Carrie").classes("w-74")
	ui.label("James")
with ui.row().style("gap: 6.5rem"):
	ui.space()
	total = ui.label("0/" + str(len(climbs["edie"]))).classes("w-74.5")
	total2 = ui.label("0/" + str(len(climbs["chris"]))).classes("w-74.5")
	total3 = ui.label("0/" + str(len(climbs["carrie"]))).classes("w-74.5")
	total4 = ui.label("0/" + str(len(climbs["james"])))

totals = [total, total2, total3, total4]
score = 0
score2 = 0
score3 = 0
score4 = 0
scoreT = 0
ts2 = "0/14"
ts = "0/14"


slider = ui.slider(min=0, max=1, step=1/14, value = 0)
slider.visible = False
slider2 = ui.slider(min=0, max=1, step=1/14, value = 0)
slider2.visible = False
slider3 = ui.slider(min=0, max=1, step=1/14, value = 0)
slider3.visible = False
slider4 = ui.slider(min=0, max=1, step=1/16, value = 0)
slider4.visible = False

sliders = [slider, slider2, slider3, slider4]
with ui.row().style("gap: 4.5rem"):
	ui.linear_progress(show_value = False, size="20px", color="#778899").bind_value_from(slider, "value").classes("w-64")
	ui.space()
	ui.linear_progress(show_value = False, size="20px", color="#778899").bind_value_from(slider2, "value").classes("w-64")
	ui.space()
	ui.linear_progress(show_value = False, size="20px", color="#778899").bind_value_from(slider3, "value").classes("w-64")
	ui.space()
	ui.linear_progress(show_value = False, size="20px", color="#778899").bind_value_from(slider4, "value").classes("w-64")

def update(list, i, event, per):
	list[i]["done"] = event.value
	score = sum(1 for x in list if x["done"])
	sliders[per].value = score/len(list)
	sub_score = 0
	for climber in climbs:
		climber = climbs[climber]
		sub_score += sum(1 for x in climber if x["done"])
	sliderT.value = sub_score/58
	totals[per].text = str(score) + "/" + str(len(list))
#	global score
#	global scoreT
#	if event.value:
#		score += 1
#		scoreT += 1
#	else:
#		score += -1
#		scoreT += -1
	#sliderT.value = scoreT/58
	#slider.value = score/14
	#ts = str(score) + "/14"
	#total.text = ts

def on_check2(event):
	global score2
	global scoreT
	if event.value:
		score2 += 1
		scoreT += 1
	else:
		score2 += -1
		scoreT += -1
	slider2.value = score2/14
	sliderT.value = scoreT/58
	ts = str(score2) + "/14"
	total2.text = ts

def on_check3(event):
	global score3
	global scoreT
	if event.value:
		scoreT += 1
		score3+= 1
	else:
		scoreT += -1
		score3 += -1
	sliderT.value = scoreT/58
	slider3.value = score3/14
	ts = str(score3)+"/14"
	total3.text = ts

def on_check4(event):
	global score4
	global scoreT
	if event.value:
		scoreT += 1
		score4 += 1
	else:
		scoreT += -1
		score4 += -1
	sliderT.value = scoreT/58
	slider4.value = score4/16
	ts = str(score4)+"/16"
	total4.text = ts


def climb_to_ui(list, i, per, james = False):
	if i >= len(list):
		ui.label("").classes("w-92")
	else:
		if james:
			ui.checkbox("Lane: " + str(list[i]["lane"]) + " | Grade: " + list[i]["grade"], on_change= lambda event: update(list, i, event, per))
		else:
			ui.checkbox("Lane: " + str(list[i]["lane"]) + " | Grade: " + list[i]["grade"], on_change= lambda event: update(list, i, event, per)).classes("w-92")
for i in range(0, n_rows):
	with ui.row().style("gap: 2rem"):
		ui.space()
		climb_to_ui(climbs["edie"], i, 0)
		climb_to_ui(climbs["chris"], i, 1)
		climb_to_ui(climbs["carrie"], i, 2)
		climb_to_ui(climbs["james"], i, 3, True)
ui.run()
