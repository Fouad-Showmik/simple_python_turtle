
import turtle
import random
import time
turtle.setup(1, 1)
screen = turtle.Screen()
screen.bgcolor("black")
screen.tracer(0)


root=screen.getcanvas().winfo_toplevel()
root.attributes("-fullscreen", True)


t=turtle.Turtle()
t.speed(0)
t.hideturtle()

#colors=['red', 'green', 'blue', 'yellow', 'magenta', 'cyan']
radius=0
angle=59
max_radius=200
step=1


while True:
    t.color(random.choice(['red', 'green', 'blue', 'yellow', 'magenta', 'cyan', 'orange', 'pink', 'white', 'cyan']))
    t.circle(radius)
    t.left(angle)

    radius+=step
    if radius>max_radius:
        radius=0
        t.clear()
    screen.update()

    time.sleep(0.01)


#===================================================


##Use the below snippet to Import as GIF (for that, you need GPL GhostScript and pip install pillow)


# import turtle
# import random
# from PIL import Image
# import os
# import glob
#
# # Create folder for frames
# if not os.path.exists("frames"):
#     os.makedirs("frames")
#
# # Setup turtle
# screen = turtle.Screen()
# #screen.bgcolor("black")
# screen.setup(width=600, height=600)
# screen.tracer(0)
# t = turtle.Turtle()
# t.speed(0)
# t.hideturtle()
#
# colors = ['red', 'green', 'blue', 'yellow', 'magenta', 'cyan', 'orange', 'pink', 'white']
# angle = 59
# radius = 0
# max_radius = 100  # smaller for GIF
# frame_count = 0
#
# # Draw spiral and save frames
# while radius <= max_radius:
#     t.color(random.choice(colors))
#     t.circle(radius)
#     t.left(angle)
#     radius += 1
#     screen.update()
#
#     # Save frame
#     filename = f"frames/frame_{frame_count:03d}.ps"
#     screen.getcanvas().postscript(file=filename)
#     frame_count += 1
#
# turtle.bye()
#
# # Convert frames to GIF
# frames = []
# for ps_file in sorted(glob.glob("frames/*.ps")):
#     im = Image.open(ps_file)
#     im = im.convert("RGB")
#     frames.append(im)
#
# frames[0].save("spiral_animation.gif", format="GIF",
#                append_images=frames[1:], save_all=True, duration=50, loop=0)
