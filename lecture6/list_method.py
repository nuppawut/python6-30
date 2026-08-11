heroes = ["Iron Man", "Thor", "Hulk", "Superman", 'Spider Man',]
h2 = ["dr. Strange", "cpt. America", "black panther", "Ant Man"]

heroes.insert(0, h2[0])
print(heroes.index('Thor'))
heroes.insert(heroes.index('Thor'), h2[1])
print(heroes)
heroes.remove("Wonder Woman")
heroes.append('Ant Man')
print(heroes)
heroes.sort()
print(heroes)
heroes.reverse()
print(heroes)
newheroes = heroes
newheroes[0] = ('Wonderwoman')
print(heroes)
copyheroes = [] + heroes
print(copyheroes)
copyheroes[0] = ('Hanuman')
print(heroes)
print(copyheroes)

