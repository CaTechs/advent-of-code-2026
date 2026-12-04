from utils import *



def findPatternSize(barCode):
	# On test des tailles croissantes, vu qu'on veut la plus petite possible
	for size in range(1, len(barCode) + 1):
		if testPatternSize(barCode, size):
			return size


def testPatternSize(barCode, size):
	if size == len(barCode):
		return True # Le pattern fait la taille du barCode, ça marchera avec certitude
	# Le pattern, c'est les "size" premiers charactères
	pattern = barCode[:size]
	
	# On a autant de slot que la taille du barCode divisé par la taille du pattern, +1 pour le slot incomplet à la fin
	# On commence à 1 parce qu'on peut skip le premier slot, vu que c'est la base du pattern
	for i in range(1, (len(barCode) // size) + 1):
		# On prend un slot de taille size
		slot = barCode[i*size:(i+1)*size]
		
		# Et on test, en replaçant le pattern connu si y'a eu des modifs
		success, pattern = testSlot(slot, pattern)
		if not success:
			# N'a pas matché, on peut s'arrêter là pour cette taille
			return False
	# On est arrivé jusqu'au bout, on est gucci
	return True

def testSlot(slot, pattern):
	newPattern = []
	for i in rLen(slot):
		# Les deux matchent OU le slot a un wildcard
		# On peut donc maintenir le pattern
		if slot[i] == pattern[i] or slot[i] == "?":
			newPattern.append(pattern[i])

		# Le pattern a un wildcard mais pas le slot
		# Il faut donc verrouiller cette couleur dans le pattern et on perd le wildcard
		elif pattern[i] == "?":
			newPattern.append(slot[i])
		
		# On ne match pas et on a pas de wilcard pour nous sauver, ça ne marche donc pas
		else:
			return (False, newPattern)
	return (True, newPattern)

def day4():
	barCodes = loadFileByLine(4)
	tot = 0
	for barCode in barCodes:
		tot += findPatternSize(barCode)
	return tot


def day4PartTwo():
	barCodes = loadFileByLine(4)
	#On regroupe nos lignes en une seule méga ligne, et go
	megaBarCodeOfDeath = "".join(barCodes)
	return findPatternSize(megaBarCodeOfDeath)

print(day4())
print(day4PartTwo())