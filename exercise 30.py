from turtle import*
from random import randint
bgcolor('darkblue')
colors = ['white','yellow','orange']
for i in range(1,100):
    color(colors[i%3])
    up()
    goto(randint(-200,200),randint(-200,200))
    down()
    dot(randint(1,8))
    
