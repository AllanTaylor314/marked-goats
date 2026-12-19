MAGIC_NUMBERS = [4096, 16384, 1, 256]

BASE_COMMAND = "/summon minecraft:goat {x} -50 {z} {{UUID:[I; 0,0,0,30003],IsScreamingGoat:{}b}}"

def generate_command(type_index, is_kid, is_screaming):
    x = type_index * 3
    style_index = (is_kid * 2 + is_screaming)
    z = 3 * style_index
    cmd = f"/summon minecraft:goat {x} -50 {z}"
    uuid = [0]*4
    uuid[style_index] = MAGIC_NUMBERS[type_index]
    cmd += f" {{UUID:[I; {uuid[0]},{uuid[1]},{uuid[2]},{uuid[3]}]"
    if is_screaming:
        cmd += ",IsScreamingGoat:1b"
    if is_kid:
        cmd += ",Age:-24000,AgeLocked:1b"
    cmd += ",NoAI:1b}"
    return cmd

for is_kid in [False, True]:
    for is_screaming in [False, True]:
        for type_index in range(4):
            command = generate_command(type_index, is_kid, is_screaming)
            print(command)
