from monte_carlo import makeScLaps, generateRandomScEvents
from simulator import simulateProbabilisticRace
def optimiseForProbabilistic(track, track_temp, air_temp, allstrategies):
    stratTimes = []
    scEvents = generateRandomScEvents(track)
    return 0