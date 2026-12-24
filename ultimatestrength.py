def ultimatestrength(stress):
    big = stress[0]
    for i in stress:
        if i > big:
            big = i
    return big
