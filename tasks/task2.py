# Task: cho 1 day so (10, 30, 15, 8, 2, 9), tim uoc so chung lon nhat va tim boi so chung nho nhat trong day so do

num_list = [0, 0, 0, 0, 0]


# function to return gcd of a and b
def gcd(a, b):
    if a == 0:
        return b
    return gcd(b % a, a)


# htt#ps://stackoverflow.com/questions/5611751/gcd-and-lcm-relation
# LCM(a, b) = (a x b) / GCD(a,b) or GCD(a,b) = (a x b) / LCM(a, b)
def lcm(a, b):
    return a * b // gcd(a, b)


# Function to find gcd in array
def findgcd(array):
    err = "Undefined because array contains zeroes"
    if 0 in array:
        return err
    res = array[0]
    for num in array[1:]:
        res = gcd(num, res)
        # If res becomes 1 at any iteration then it remains 1
        # So no need to check further
        if res == 1:
            return 1
    return res


def findlcm(array):
    err = "Undefined because array contains zeroes"
    if 0 in array:
        return err
    res = array[0]
    for num in array[1:]:
        res = lcm(num, res)
        if res == 1:
            return 1
    return res


print(f"Uoc so chung lon nhat: {findgcd(num_list)}")
print(f"Boi so chung nho nhat: {findlcm(num_list)}")
