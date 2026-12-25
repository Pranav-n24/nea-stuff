from lap_model import getFinalLapTime
from info import getLaps, getScLoss
import numpy as np
def simulateRace(track, simulation_type, track_temp, air_temp, event, tyres, stints):
    tyres = list(tyres)
    laps = getLaps(track)
    total = 0
    stint = 0
    tlife = 1
    ctyre = tyres[stint]
    pitlaps = (np.cumsum(stints)[:-1] + 1).tolist()
    for i in range(1, laps+1):
        if i in event and not i in pitlaps: #safety car
            total += getFinalLapTime(track, air_temp, track_temp, ctyre, tlife, False, simulation_type, True)
            total += getScLoss(track)
        elif i not in event and i in pitlaps: #pit lap 
            total += getFinalLapTime(track, air_temp, track_temp, ctyre, tlife, True, simulation_type, False)
            stint += 1
            tlife = 1
            ctyre = tyres[stint]
        elif i in event and i in pitlaps: #safety car + pit lap
            total += getFinalLapTime(track, air_temp, track_temp, ctyre, tlife, True, simulation_type, True)
            total += getScLoss(track)
            stint += 1
            tlife = 1
            ctyre = tyres[stint]
        else:
            total += getFinalLapTime(track, air_temp, track_temp, ctyre, tlife, False, simulation_type, False)
        tlife += 1
    return total