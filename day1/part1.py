def readInput():
    lines = []
    file = open("input", "r")
    for line in file:
        lines.append(line.strip())
    file.close()
    return lines

IDs = readInput()
id_dict = {}

for id in IDs:
    if id in id_dict:
        id_dict[id]=id_dict[id] + 1
    else:
        id_dict[id] = 1

sorted_id_dict = list(dict(sorted(id_dict.items(), key=lambda item: item[1], reverse=True)).items())

print(id_dict)
print(sorted_id_dict)

result = int(sorted_id_dict[0][0]) * int(sorted_id_dict[1][0]) * int(sorted_id_dict[2][0])

print(result)