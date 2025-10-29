#!/usr/bin/env python3
import sys
def circumference (radius):
     return 2.0 * 3.14 * radius
def area (radius):
    return 3.14 * radius * radius


if __name__ == "__main__":
    r = float (sys.argv[1])
    p = circumference (r)
    print (p)
    s = area (r)
    print (s)






