from monte_carlo import makeScLaps, generateRandomScEvents
from simulator import simulateRace
import statistics
def optimiseForProbabilistic(track, track_temp, air_temp, allStrategies):
    scEvents = generateRandomScEvents(track)
    stratValues = []
    for strategy in allStrategies:
        templist = []
        for event in scEvents:
            t = simulateRace(track, "probabilistic", track_temp, air_temp, event, strategy[0], strategy[1])
            templist.append(t)
        stratValues.append([statistics.mean(templist), statistics.stdev(templist)])
    