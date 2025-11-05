import subprocess
import sys

subprocess.check_call([sys.executable, '-m', 'pip', 'install', 'keyboard'])

import turtle
import random
import keyboard

print('hello, welcome to circle drawer, please finish setup')
set_shape = input('what shape would you want(square or pentagon):')
times_of_repeat = input('how many times you want to repeat(recommened over 50):')
set_colour = input('what colour would you want(set or rainbow):')
set_pensize = input('what pen size would you want:')
set_penspeed = input('what speed would you want:')
print('hold b to stop program')
print('thank you for completing the setup, program will start in a short while')

times_of_repeat = int(times_of_repeat)
set_pensize = int(set_pensize)
set_penspeed = int(set_penspeed)

screen = turtle.Screen()
screen.colormode(255)
pen = turtle.Turtle()
pen.speed(set_penspeed)
pen.pensize(set_pensize)
if set_shape == 'square':
    for i in range(times_of_repeat):
        r = random.randint(0, 255)
        g = random.randint(0, 255)
        b = random.randint(0, 255)
        random_color = (r, g, b)
        if set_colour == 'rainbow':
            pen.color(random_color)
        else:
            pen.color(set_colour)
        for i in range(4):
            pen.forward(100)
            pen.right(90 + i)
        if keyboard.is_pressed('b'):
            print(' ')
            print('program force quitted')
            break
if set_shape == 'pentagon':
    for i in range(times_of_repeat):
        r = random.randint(0, 255)
        g = random.randint(0, 255)
        b = random.randint(0, 255)
        random_color = (r, g, b)
        if set_colour == 'rainbow':
            pen.color(random_color)
        else:
            pen.color(set_colour)
        for i in range(5):
            pen.forward(100)
            pen.right(60 + i)
        if keyboard.is_pressed('b'):
            print(' ')
            print('program force quitted')
            break

print(' ')
print('program finished, thank you for using my program, for more information please go to my youtube channel Andy暗地')

