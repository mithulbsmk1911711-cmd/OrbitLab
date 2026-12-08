import math

def subtract(a,b):
    return (a[0] - b[0], a[1] - b[1])
    
def magnitude(vector):
     magnit = math.hypot(vector[0],vector[1])
     return magnit
    
def scale(vector,number):
     return (vector[0] * number,vector[1] * number)

def add(a, b):
    return (a[0] + b[0], a[1] + b[1])
sun_gravity = (-5, 0)
mars_gravity = (-2, 1)

total = add(sun_gravity, mars_gravity)
