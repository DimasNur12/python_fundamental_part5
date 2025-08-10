teman_teman = {
    "dms":"dimas nur",
    "rat":"ratna komalla",
    "cuy":"cuy surucuyu",
    "aw":"aeeeeeeeeeee"

}

friends = teman_teman

print(f"temnan_teman: {teman_teman}\n")
print(f"friends: {friends}\n")

teman_teman["dms"] = "dimmas keren cuuuy"
print(f"temnan_teman: {teman_teman}\n")
print(f"friends: {friends}\n")

# pop dictionary (bersasarkan key)
dataasep = friends.pop("cuy")
print(f"data asep = {dataasep}\n")
print(f"friends = {friends}\n")

# popitem dictionary (teakhir aja)
dataTerakhir = friends.popitem()
print(f"data terakhir = {dataTerakhir}\n")
print(f"friends = {friends}\n")
