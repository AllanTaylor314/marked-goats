import uuid
from tqdm import tqdm

MODULUS_BITS = 48
MODULUS_MASK = 281474976710655
MULTIPLIER = 25214903917
INCREMENT = 11


# def guid_to_random_index(guid: uuid.UUID) -> int:
def guid_to_random_index(guid_hash) -> int:
    """
    Converts a GUID to a random index using a linear congruential generator (LCG).

    Args:
        guid (uuid.UUID): The GUID to convert.

    Returns:
        int: A random index derived from the GUID.
    """
    # XOR the four int32 values of the GUID to get a single integer
    # guid_hash = guid.int ^ (guid.int >> 32) ^ (guid.int >> 64) ^ (guid.int >> 96)


    # Set the seed for the LCG using the XORed integer
    seed = (guid_hash ^ MULTIPLIER) & MODULUS_MASK

    # Apply the LCG formula
    new_seed = (seed * MULTIPLIER + INCREMENT) & MODULUS_MASK

    return new_seed >> (MODULUS_BITS - 2)


# assert guid_to_random_index(uuid.UUID(int=0)) == 2
# assert guid_to_random_index(uuid.UUID(int=1)) == 2
# assert guid_to_random_index(uuid.UUID(int=4096)) == 0

# counts = [0, 0, 0, 0]
# for i in tqdm(range(2**32), ascii=True):
#     index = guid_to_random_index(i)
#     counts[index] += 1

# print(counts) # [1073742105, 1073740992, 1073742100, 1073742099]

firsts = [[], [], [], []]
# for i in tqdm(range(2**32), ascii=True):
for i in [2 ** j for j in range(32)]:
    index = guid_to_random_index(i)
    firsts[index].append(i)
    if min(map(len, firsts)) >= 10:
        break

for i, lst in enumerate(firsts):
    print(f"Index {i}: {lst[:10]} ...")
