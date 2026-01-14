def findTaskPairForSlot(taskDurations, slotLength):
    seen = {}  # maps duration -> index

    for i, duration in enumerate(taskDurations):
        needed = slotLength - duration
        if needed in seen:
            return [seen[needed], i]
        seen[duration] = i

    return [-1, -1]



