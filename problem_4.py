
def nb_dig(n, d):
    count = 0
    for i in range(n+1):
        square = i**2
        result = str(square).count(str(d))
        count = count + result
    return count

print(nb_dig(5, 2))