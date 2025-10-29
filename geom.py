#!/usr/bin/env python3
import sys
def circumference (radius):
     return 2.0 * 3.14 * radius
if __name__ == "__main__":
    r = float (sys.argv[1])
    p = circumference (r)
    print (p)






