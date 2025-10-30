#!/usr/bin/env python3
import sys
import math
def circumference (radius):
<<<<<<< HEAD
     return 2.0 * 3.1415 * radius
def area (radius):
    return 3.1415 * radius * radius
=======
    return 2.0 * math.pi * radius
def area (radius):
    return math.pi * radius * radius

>>>>>>> libmath


if __name__ == "__main__":
    if len (sys.argv) != 2:
        sys.exit ("usage: %s <radius>" % sys.argv[0])
    r = float (sys.argv[1])
    p = circumference (r)
    print (p)
    s = area (r)
    print (s)






