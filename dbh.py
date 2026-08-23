from nicegui import ui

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
	total = ui.label("0/14").classes("w-74.5")
	total2 = ui.label("0/14").classes("w-74.5")
	total3 = ui.label("0/14").classes("w-74.5")
	total4 = ui.label("0/16")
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
with ui.row().style("gap: 4.5rem"):
	ui.linear_progress(show_value = False, size="20px", color="#778899").bind_value_from(slider, "value").classes("w-64")
	ui.space()
	ui.linear_progress(show_value = False, size="20px", color="#778899").bind_value_from(slider2, "value").classes("w-64")
	ui.space()
	ui.linear_progress(show_value = False, size="20px", color="#778899").bind_value_from(slider3, "value").classes("w-64")
	ui.space()
	ui.linear_progress(show_value = False, size="20px", color="#778899").bind_value_from(slider4, "value").classes("w-64")

def on_check(event):
	global score
	global scoreT
	if event.value:
		score += 1
		scoreT += 1
		#slider.value += 0.05
	else:
		score += -1
		scoreT += -1
		#slider.value += -0.05
	sliderT.value = scoreT/58
	slider.value = score/14
	ts = str(score) + "/14"
	total.text = ts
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

with ui.row().style("gap: 2rem"):
	ui.space()
	ui.checkbox("Lane: 8 | Grade: 5.10b", on_change=on_check).classes("w-92")
	ui.checkbox("Lane: 7 | Grade: 5.11c", on_change=on_check2).classes("w-92")
	ui.checkbox("Lane: 2 | Grade: 5.9", on_change=on_check3).classes("w-92")
	ui.checkbox("Lane: 1 | Grade: 5.13b", on_change=on_check4)

with ui.row().style("gap: 2rem"):
	ui.space()
	ui.checkbox("Lane: 10 | Grade: 5.10d", on_change=on_check).classes("w-92")
	ui.checkbox("Lane: 9 | Grade: 5.10d", on_change=on_check2).classes("w-92")
	ui.checkbox("Lane: 3 | Grade: 5.10a", on_change=on_check3).classes("w-92")
	ui.checkbox("Lane: 1 | Grade: 5.11a", on_change=on_check4)
with ui.row().style("gap: 2rem"):
	ui.space()
	ui.checkbox("Lane: 11 | Grade: 5.7", on_change=on_check).classes("w-92")
	ui.checkbox("Lane: 12 | Grade: 5.10c", on_change=on_check2).classes("w-92")
	ui.checkbox("Lane: 6 | Grade: 5.10b", on_change=on_check3).classes("w-92")
	ui.checkbox("Lane: 2 | Grade: 5.11b", on_change=on_check4)
with ui.row().style("gap: 2rem"):
	ui.space()
	ui.checkbox("Lane: 11 | Grade: 5.11a", on_change=on_check).classes("w-92")
	ui.checkbox("Lane: 13 | Grade: 5.11b", on_change=on_check2).classes("w-92")
	ui.checkbox("Lane: 8 | Grade: 5.11d", on_change=on_check3).classes("w-92")
	ui.checkbox("Lane: 3 | Grade: 5.12a", on_change=on_check4)

with ui.row().style("gap: 2rem"):
	ui.space()
	ui.checkbox("Lane: 13 | Grade: 5.10a", on_change=on_check).classes("w-92")
	ui.checkbox("Lane: 20 | Grade: 5.10b", on_change=on_check2).classes("w-92")
	ui.checkbox("Lane: 12 | Grade: 5.12a", on_change=on_check3).classes("w-92")
	ui.checkbox("Lane: 4 | Grade: 5.11c", on_change=on_check4)

with ui.row().style("gap: 2rem"):
	ui.space()
	ui.checkbox("Lane: 15 | Grade: 5.10b", on_change=on_check).classes("w-92")
	ui.checkbox("Lane: 20 | Grade: 5.8", on_change=on_check2).classes("w-92")
	ui.checkbox("Lane: 14 | Grade: 5.9", on_change=on_check3).classes("w-92")
	ui.checkbox("Lane: 4 | Grade: 5.12d", on_change=on_check4)

with ui.row().style("gap: 2rem"):
	ui.space()
	ui.checkbox("Lane: 16 | Grade: 5.11a", on_change=on_check).classes("w-92")
	ui.checkbox("Lane: 21 | Grade: 5.11b", on_change=on_check2).classes("w-92")
	ui.checkbox("Lane: 15 | Grade: 5.11c", on_change=on_check3).classes("w-92")
	ui.checkbox("Lane: 5 | Grade: 5.10c", on_change=on_check4)

with ui.row().style("gap: 2rem"):
	ui.space()
	ui.checkbox("Lane: 16 | Grade: 5.6", on_change=on_check).classes("w-92")
	ui.checkbox("Lane: 23 | Grade: 5.9", on_change=on_check2).classes("w-92")
	ui.checkbox("Lane: 22 | Grade: 5.6", on_change=on_check3).classes("w-92")
	ui.checkbox("Lane: 5 | Grade: 5.12c", on_change=on_check4)

with ui.row().style("gap: 2rem"):
	ui.space()
	ui.checkbox("Lane: 17 | Grade: 5.11b", on_change=on_check).classes("w-92")
	ui.checkbox("Lane: 23 | Grade: 5.11d", on_change=on_check2).classes("w-92")
	ui.checkbox("Lane: 22 | Grade: 5.10a", on_change=on_check3).classes("w-92")
	ui.checkbox("Lane: 6 | Grade: 5.11d", on_change=on_check4)

with ui.row().style("gap: 2rem"):
	ui.space()
	ui.checkbox("Lane: 17 | Grade: 5.6", on_change=on_check).classes("w-92")
	ui.checkbox("Lane: 26 | Grade: 5.8", on_change=on_check2).classes("w-92")
	ui.checkbox("Lane: 26 | Grade: 5.11d", on_change=on_check3).classes("w-92")
	ui.checkbox("Lane: 7 | Grade: 5.12c", on_change=on_check4)


with ui.row().style("gap: 2rem"):
	ui.space()
	ui.checkbox("Lane: 21 | Grade: 5.8", on_change=on_check).classes("w-92")
	ui.checkbox("Lane: 27 | Grade: 5.11c", on_change=on_check2).classes("w-92")
	ui.checkbox("Lane: 28 | Grade: 5.12a", on_change=on_check3).classes("w-92")
	ui.checkbox("Lane: 9 | Grade: 5.13a", on_change=on_check4)

with ui.row().style("gap: 2rem"):
	ui.space()
	ui.checkbox("Lane: 25 | Grade: 5.10a", on_change=on_check).classes("w-92")
	ui.checkbox("Lane: 28 | Grade: 5.11a", on_change=on_check2).classes("w-92")
	ui.checkbox("Lane: 29 | Grade: 5.12b", on_change=on_check3).classes("w-92")
	ui.checkbox("Lane: 10 | Grade: 5.12a", on_change=on_check4)

with ui.row().style("gap: 2rem"):
	ui.space()
	ui.checkbox("Lane: 27 | Grade: 5.10a", on_change=on_check).classes("w-92")
	ui.checkbox("Lane: 29 | Grade: 5.10c", on_change=on_check2).classes("w-92")
	ui.checkbox("Lane: 31 | Grade: 5.10d", on_change=on_check3).classes("w-92")
	ui.checkbox("Lane: 14 | Grade: 5.12b", on_change=on_check4)

with ui.row().style("gap: 2rem"):
	ui.space()
	ui.checkbox("Lane: 30 | Grade: 5.7", on_change=on_check).classes("w-92")
	ui.checkbox("Lane: 30 | Grade: 5.11b", on_change=on_check2).classes("w-92")
	ui.checkbox("Lane: 31 | Grade: 5.9", on_change=on_check3).classes("w-92")
	ui.checkbox("Lane: 24 | Grade: 5.12d", on_change=on_check4)

with ui.row().style("gap: 2rem"):
	ui.space()
	ui.label("").classes("w-92")
	ui.label("").classes("w-92")
	ui.label("").classes("w-92")
	ui.checkbox("Lane: 24 | Grade: 5.10c", on_change=on_check4)

with ui.row().style("gap: 2rem"):
	ui.space()
	ui.label("").classes("w-92")
	ui.label("").classes("w-92")
	ui.label("").classes("w-92")
	ui.checkbox("Lane: 25 | Grade: 5.12c", on_change=on_check4)

#ui.checkbox("Lane: 10 | Grade: 5.10d", on_change=on_check)
#ui.checkbox("Lane: 11 | Grade: 5.7", on_change=on_check)
#ui.checkbox("Lane: 11 | Grade: 5.11a", on_change=on_check)
#ui.checkbox("Lane: 13 | Grade: 5.10a", on_change=on_check)
#ui.checkbox("Lane: 15 | Grade: 5.10b", on_change=on_check)
#ui.checkbox("Lane: 16 | Grade: 5.11a", on_change=on_check)
#ui.checkbox("Lane: 16 | Grade: 5.6", on_change=on_check)
#ui.checkbox("Lane: 17 | Grade: 5.11b", on_change=on_check)
#ui.checkbox("Lane: 17 | Grade: 5.6", on_change=on_check)
#ui.checkbox("Lane: 21 | Grade: 5.8", on_change=on_check)
#ui.checkbox("Lane: 25 | Grade: 5.10a", on_change=on_check)
#ui.checkbox("Lane: 27 | Grade: 5.10a", on_change=on_check)

#slider = ui.slider(min=0, max=0.7, step=0.05, value = 0)
#ui.linear_progress().bind_value_from(slider, "value")

ui.run()
#
