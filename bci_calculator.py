def calculate_bci(defects):

    if len(defects) == 0:
        return 100

    total = 0

    for d in defects:
        total += d

    score = 100 - (total / len(defects) * 5)

    return round(max(score,0),2)


def calculate_critical(defects):

    if len(defects) == 0:
        return 100

    return round(100 - (max(defects) * 10),2)