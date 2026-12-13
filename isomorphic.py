s = "egg"
t = "adda"

if len(s) != len(t):
    print("Not Isomorphic")
    exit
map_s_to_t = {}
map_t_to_s = {}
for char_s,char_t in zip(s,t):
    if char_s in map_s_to_t and map_s_to_t[char_s] != char_t:
        print("Not Isomorphic")
        exit
    if char_t in map_t_to_s and map_t_to_s[char_t] != char_s:
        print("Not Isomorphic")
        exit
    map_s_to_t[char_s] = char_t
    map_t_to_s[char_t] = char_s
print("Isomorphic String")