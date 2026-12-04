from info import getLaps
from itertools import product
#actual combination generator
def stCombinations(s, m, h, n):
    result = []
    def generate(sequence, s_left, m_left, h_left, start):
        if len(sequence) == n:
            result.append("".join(sequence))
            return
        if start <= 0 and s_left > 0:
            generate(sequence + ["S"], s_left - 1, m_left, h_left, 0)
        if start <= 1 and m_left > 0:
            generate(sequence + ["M"], s_left, m_left - 1, h_left, 1)
        if start <= 2 and h_left > 0:
            generate(sequence + ["H"], s_left, m_left, h_left - 1, 2)
    generate([], s, m, h, 0)
    return result
#the final thing
def generateLegalSequence(s, m, h, mps):
    min_stints = 3 if mps else 2
    sequences = []
    for stints in range(min_stints, 5):
        sequences.append(stCombinations(s, m, h, stints))
    return sequences
#making stint length combinations
def generateStintLengths(laps, stints):
    average_length = laps // stints
    possible_pit_laps = [range(average_length*i-5, average_length*i+6) for i in range(1, stints)]
    strategies = []
    for pit_laps in product(*possible_pit_laps): 
        stint_lengths = [] 
        previous_pit = 0
        for pit_lap in pit_laps: 
            stint_lengths.append(pit_lap-previous_pit) 
            previous_pit = pit_lap
        stint_lengths.append(laps-previous_pit)
        strategies.append(stint_lengths)
    return strategies

def sortstints(subsubsequence, subsubstint): # 'SM', [34, 44]
    subsubsequence = list(subsubsequence)
    substintc = subsubstint.copy()
    final = [None for i in range(len(substintc))]
    while "S" in subsubsequence:
        numsubstint = [x for x in substintc if x is not None]
        idx = substintc.index(min(numsubstint))
        final[idx] = "S"
        substintc[idx] = None
        subsubsequence[subsubsequence.index("S")] = None
    while "M" in subsubsequence:
        numsubstint = [x for x in substintc if x is not None]
        idx = substintc.index(min(numsubstint))
        final[idx] = "M"
        substintc[idx] = None
        subsubsequence[subsubsequence.index("M")] = None
    final = ["H" if x is None else x for x in final]
    return ''.join(final)
 
def generateCompleteStrategySequence(s, m, h, mps, track): 
    laps = getLaps(track)
    sequence = generateLegalSequence(s, m, h, mps) #eg: [['SM', 'SH', 'MM', 'MH'], ['SMM', 'SMH', 'MMH'], ['SMMH']]
    #sequence -> nested list: [[2 stints], [3 stints], [4 stints]] (tyre combinations) 2, 3, 4 stints
    min_stints = 3 if mps else 2
    stints = []
    for i in range(min_stints, 5, 1):
        tstints = generateStintLengths(laps, i)
        stints.append(tstints)
    #shortened eg -> [[[34, 44], [35, 43], [36, 42],.....], [3 stints], [4 stints]]
    #stints -> nested list: [[2 stints], [3 stints], [4 stints]] (stint lengths) 2, 3, 4 stints: [[], [], [].......] <- stint
    completestrategylist = [[], [], []]
    for subsequence in sequence: #subsequence eg: ['SM', 'SH', 'MM', 'MH']
        substint = stints[sequence.index(subsequence)] #eg: [2 stints] -> [[34, 44], [35, 43], [36, 42],.....], according to subsequence index
        for subsubstint in substint: #eg: [34, 44]
            for subsubsequence in subsequence: #eg: 'SM'
                completestrategylist[0].append(sortstints(subsubsequence, subsubstint))
                completestrategylist[1].append(subsubstint)
    for i in range(len(completestrategylist[0])):
        completestrategylist[2].append(i+1)
    return(completestrategylist)

x = generateCompleteStrategySequence(1, 2, 1, False, "canada")
for i in range(100):
    print(x[0][i], x[1][i], x[2][i])