from info import getLaps
import random
#user input
def makeScLaps(start, length):
    SClaps = []
    for i in range(len(start)):
        st = start[i]
        ln = length[i]
        for j in range(ln):
            SClaps.append(st)
            st += 1
    return SClaps
#same thing
def isValidScSequence(start, length, track):
    start = list(map(int, start.split()))
    length = list(map(int, length.split()))
    if len(start) != len(length):
        return False
    lim = getLaps(track)
    SClaps = makeScLaps(start, length)
    if min(SClaps) >= 1 and max(SClaps) <= lim and len(SClaps) == len(set(SClaps)):
        return True
    return False
#making random safety car events
def generateRandomScEvents(track):
    lim = getLaps(track)
    i = 0
    events = []
    while i < 50:
        start = []
        length = []
        n = random.randint(1, 6)
        for x in range(n):
            start.append(random.randint(1, lim))
            length.append(random.randint(2, 3))
        if isValidScSequence(' '.join(list(map(str, start))), ' '.join(list(map(str, length))), track):
            events.append(makeScLaps(start, length))
            i += 1
    return events

#not a user input
def isValidPitSequence(laps, ncomp, track):
    lim = getLaps(track)
    if min(laps) > 1 and max(laps) <= lim and len(laps) <= ncomp-1 and len(laps) == len(set(laps)):
        return True
    return False

x = generateRandomScEvents("monaco")
for i in x:
    print(i)