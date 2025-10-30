#!/usr/bin/env python3
import sys
def circumference (radius):
     return 2.0 * 3.1415 * radius
def area (radius):
    return 3.1415 * radius * radius


if __name__ == "__main__":
    if len (sys.argv) != 2:
        sys.exit ("usage: %s <radius>" % sys.argv[0])
    r = float (sys.argv[1])
    p = circumference (r)
    print (p)
    s = area (r)
    print (s)






