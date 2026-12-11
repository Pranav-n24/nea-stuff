from lap_model import getFinalLapTime
from info import getLaps, getScLoss
def simulateRace(track, simulation_type, track_temp, air_temp, event, tyres, stints):
    tyres = list(tyres)
    laps = getLaps(track)
    total = 0
    stint = 0
    tlife = 0
    ctyre, cstint = tyres[stint], stints[stint]
    for i in range(1, laps+1):
        if i in event and not i in stints: #safety car
            total += getFinalLapTime(track, air_temp, track_temp, ctyre, tlife, False, simulation_type, True)
            total += getScLoss(track)
        elif i not in event and i in stints: #pit lap 
            total += getFinalLapTime(track, air_temp, track_temp, ctyre, tlife, True, simulation_type, False)
            stint += 1
            tlife = 0
            ctyre, cstint = tyres[stint], stints[stint]
        elif i in event and i in stints: #safety car + pit lap (difference, something like that)
            total += getFinalLapTime(track, air_temp, track_temp, ctyre, tlife, True, simulation_type, True)
            total += getScLoss(track)
            stint += 1
            tlife = 0
            ctyre, cstint = tyres[stint], stints[stint]
        else:
            total += getFinalLapTime(track, air_temp, track_temp, ctyre, tlife, False, simulation_type, False)
        tlife += 1
    return total