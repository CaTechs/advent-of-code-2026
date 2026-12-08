from utils import *

def readInput():
	data = loadFileByLine(8)
	seed = data[0].split(": ")[1]
	passStart = int(data[1].split(": ")[1])
	passLength = int(data[2].split(": ")[1])
	return(seed, passStart, passLength)

def findPass(seed, passStart, passLength):
	cycle = 1
	seed = doSeedTill(seed, passStart + passLength)
	return seed[passStart - 1: passStart - 1 + passLength]

def doSeedTill(seed, length):
	cycle = 1
	while len(seed) < length:
		pos = cycle - 1 # -1 parce que le premier élément d'une liste en python, c'est 0
		add = seed[pos:pos+cycle] # On sélectionne les cycles éléments
		add = add[::-1] # Inversion de la liste
		seed += add # On ajoute au bout
		cycle += 1
	return seed

def day8():
	seed, passStart, passLength = readInput()
	return doIt(seed, passStart, passLength)

def day8Part2():
	initSeed, passStart, passLength = readInput()
	passStart = passStart + 100000000000000
	cycleForThat = findCycle(passStart + passLength -len(initSeed)) # On cherche le numéro du cycle qui ajoutera les éléments du pass
	seed = doSeedTill(initSeed, cycleForThat*2) # On rempli jusqu'à pouvoir faire le cycle N, donc faut veux 2N éléments
	# AU cycle 1, on ajoute le premier élément après le seed
	# Au cycle 2, on ajoute 2 élément après seed + 1
	posStartCycle = cycleForThat*(cycleForThat - 1)//2 + len(initSeed) # Premier élément du cycle N
	posStartCycle = passStart - posStartCycle - 1 # Position du premier élément du pass dans ce cycle
	sectionOfSeed = seed[cycleForThat - 1: cycleForThat - 1 + cycleForThat] # Cycle en entier
	sectionOfSeed = sectionOfSeed[::-1] # J'inverse donc, comme demandé
	sectionOfSeed = sectionOfSeed[posStartCycle:posStartCycle + passLength] # Et on sélectionne depuis la position voulue
	return sectionOfSeed

# Som de 1 à N = N(N+1)/2
def findCycle(pos):
	n = int(pos**(1/2))
	while True:
		# Quand on ajoute les éléments du Cycle N, on aura tout ça dans la liste
		# Si on dépasse la position voulue, on sait que le cycle est celui qu'on veut
		if (n*(n+1))//2 > pos:
			return n
		n += 1

print(day8())
print(day8Part2())
