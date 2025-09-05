import random
import math
import numpy as np
from tkinter import *
from tkinter import messagebox

#The radius of the Earth at the poles in km
E_rad = 6356.75 #km 
#convert km to ft
E_rad *= 3281
#hight off the ground of the LOS Sensor
LOS_Height = float(input("Height of LOS Sensor Off Ground in Feet:"))
#hight off the ground of the tracked object
Object_Height = float(input("Height of Object Off Ground in Feet:"))
print("\n")

#SENSOR CALCULATIONS
#add LOS Sensor height to Earth's radius
LOS_H = LOS_Height
Object_H = Object_Height
LOS_Height += E_rad

#calculating the LOS using pythagorean theorem
#The LOS meets at a right angle to the Earth's radius
LOS = (LOS_Height**2 - E_rad**2)**.5

#accounting for atmospheric refraction
#LOS *= 1.06
print("The LOS of the sensor is:", round(LOS/5280, 2), "miles")

#arc length
s = E_rad * np.arccos(E_rad/LOS_Height)
print("The arc length of the sensor is:", round(s/5280, 2), "miles\n")


#OBJECT CALCULATIONS
#add Object height to Earth's radius
Object_Height += E_rad

#calculating the LOS using pythagorean theorem
#The LOS meets at a right angle to the Earth's radius
LOS2 = (Object_Height**2 - E_rad**2)**.5

#accounting for atmospheric refraction
#LOS2 *= 1.06
print("The LOS of object is:", round(LOS2/5280, 2), "miles")

#arc length
s2 = E_rad * np.arccos(E_rad/Object_Height)
print("The arc length for the object is:", round(s2/5280, 2), "miles\n")
max_LOS = (LOS2+LOS) / 5280
total_arc = (s2 + s)/5280
print("The maximum LOS between these two objects is:", round(max_LOS, 2), "miles.")
print("The maximum arc length between the LOS Sensor and the object is:", round(total_arc, 2), "miles\n")

if(max_LOS > 100 and max_LOS < 160):
    scale = 3
elif(max_LOS > 160 and max_LOS < 240):
    scale = 2
elif(max_LOS > 240):
    scale = 1
else:
    scale = 5
    

if LOS < LOS2:
    biggerLOS = LOS2/5280
else:
    biggerLOS = LOS/5280
LOS /= 5280
LOS2 /= 5280
translate = 250
scale = 900/max_LOS
#Earth's radius in miles
E_rad_m = (6356.75*3281)/(5280)
top = Tk()

def move_canvas(canvas, new_x, new_y):
    canvas.move("all", new_x - canvas.canvasx(0), new_y - canvas.canvasy(0))
    
C = Canvas(top, bg="grey", height=1000, width = 1000)
C.pack()

coord = (-E_rad_m)*scale, -E_rad_m*scale, (E_rad_m)*scale, E_rad_m*scale
#coord = 10, 10, 490, 490

# this arc represents Earth (blue ocean)
arc = C.create_arc(coord, start=0, extent=180, fill="blue", outline="blue")

# add random green "continents"
for _ in range(15):  # number of patches
    # random position within Earth's radius
    x = random.uniform(-E_rad_m*0.7, E_rad_m*0.7) * scale
    y = random.uniform(-E_rad_m, 0) * scale  # only on top half
    w = random.uniform(50, 150)   # width of continent patch
    h = random.uniform(30, 100)   # height of continent patch
    C.create_oval(x, y, x+w, y+h, fill="green", outline="green")
    
#line for LOS of Sensor
line = C.create_line(0, 0, -LOS*scale, -E_rad_m*scale, fill='white')
#line for LOS of object
line = C.create_line(0, 0, LOS2*scale, -E_rad_m*scale, fill='white')
#LOS
line = C.create_line(-LOS*scale, -E_rad_m*scale, LOS2*scale, -E_rad_m*scale, fill='white')
#Earth Radius
line = C.create_line(0, 0, 0, -E_rad_m*scale, fill='white')

C.create_text(0, -E_rad_m*scale-20, text="LOS = " + str(round(max_LOS, 2)) + " miles", fill="black")
#C.create_text(translate-((LOS/5280)*scale),400, text="LOS Sensor\n" + str(round(LOS_H/5280, 2)) + "miles", fill="black")
#C.create_text(translate+((LOS2/5280)*scale),400, text="Object\n" + str(round(Object_H/5280, 2)) + "miles", fill="black")

new_x, new_y =  LOS*scale+50, E_rad_m*scale+500
move_canvas(C, new_x, new_y)


top.mainloop()



