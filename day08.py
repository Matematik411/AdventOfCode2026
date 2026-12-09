from functools import lru_cache
# Seed: thbdfwsv
# Password start: 1458
# Password length: 16

# seed = "abcde"
# start = 60-1
# length = 8
seed = "thbdfwsv"
start = 1458-1+100000000000000
length = 16

step_lengths = {0:len(seed)}
for i in range(1, 100000000):
    step_lengths[i] = step_lengths[i-1] + i

@lru_cache(maxsize=None)
def get_step(index):
    for step, length in step_lengths.items():
        if index < length:
            return step
    raise ValueError("Index out of bounds")
# abcdeacbedccaedebca
# abcdeacbedc


@lru_cache(maxsize=None)
def get_letter(index):
    if index < len(seed):
        return seed[index]


    step = get_step(index)
    in_step_index = index - step_lengths[step - 1]

    copied_from = (step - 2) + (step - in_step_index)


    return get_letter(copied_from)


password = ""
for i in range(length):
    password += get_letter(start + i)
print(password)