import matplotlib.pyplot as plt

motion = []

def getSupers(motion,fps):
    r = fps*5
    supers = []
    for m in range(len(motion)):
        if m%r == 0:
            supers.append(m)
    return supers
