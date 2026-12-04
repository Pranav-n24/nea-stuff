from monte_carlo import makeScLaps, generateRandomScEvents
from simulator import simulateProbabilisticRace
def optimiseForProbabilistic(track, track_temp, air_temp, allstrategies):
    stratTimes = []
    scEvents = generateRandomScEvents(track)
    for i in range(len(allstrategies[0])):
        for event in scEvents:
            total = simulateProbabilisticRace(track_temp, air_temp, event, allstrategies[0][i], allstrategies[1][i])
    return 0