from utils import *
from collections import deque, defaultdict

toRight = set(["-", "F", "L"])
toLeft = set(["-", "J", "7"])
toDown = set(["|", "F", "7"])
toUp = set(["|", "J", "L"])

mapDirToSet = dict()
mapDirToSet["LEFT"] = toRight
mapDirToSet["RIGHT"] = toLeft
mapDirToSet["UP"] = toDown
mapDirToSet["DOWN"] = toUp
dirs = [("LEFT", -1, 0), ("RIGHT", 1, 0), ("UP", 0, -1), ("DOWN", 0, 1)]

mapCost = {
	".":0,
	"#":0,
	"|":2,
	"-":3,
	"F":5,
	"7":7,
	"L":11,
	"J":13,
}

def testSquare(x, y, grid, mapEq):
	poss = []
	must = []
	for g in dirs:
		d, dx, dy = g
		testAdd(d, x + dx, y + dy, poss, must, grid, mapEq[(x, y)])
	if len(must) == 2: ## Deux must, ça veut dire qu'on est à la jonction de deux traces, pas le choix
		return generateShape(must)
	elif len(must) == 1 and len(poss) == 1: # Un et un, une trace d'une part et un "." de l'autre
		return generateShape(must + poss)
	elif len(poss) == 2 and len(must) == 0: # Seulement deux ., pas le choix
		return generateShape(poss)
	else:
		return "." 

def testAdd(dir, x, y, poss, must, grid, eq):
	if not testInGrid(grid, x, y): # Le point est pas dans la grille, pas possible
		return
	
	val = grid[y][x]
	if val == "#": # C'est un mur, pas possible
		return
	# C'est un point, et il n'est pas lié au circuit courant, donc peut l'ajouter
	# Cette seconde condition n'a de sens que en partie 2
	# Donc on l'ajoute aux possibles
	if val == "." and (x,y) not in eq:
		poss.append(dir)
		return
	# C'est un circuit auquel on peut se connecter, on l'ajoute aux must
	if val in mapDirToSet[dir]:
		must.append(dir)
		return

def generateShape(dirs):
	# On a deux direction, je regarde donc la forme
	if "LEFT" in dirs:
		if "RIGHT" in dirs:
			return "-"
		if "UP" in dirs:
			return "J"
		if "DOWN" in dirs:
			return "7"
	elif "RIGHT" in dirs:
		# Pas besoin de tester "LEFT", on l'aurait eu au if d'avant
		if "UP" in dirs:
			return "L"
		if "DOWN" in dirs:
			return "F"
	else:
		# Reste donc que UP et DOWN
		return "|"

def buildGrid(grid):
	q = deque() # queue de tous les "." de la grille
	for y in rLen(grid):
		for x in rLen(grid[y]):
			if grid[y][x] == ".":
				q.append((x,y))
	while len(q) > 0:
		x, y = q.popleft()
		if grid[y][x] != ".":
			continue
		# Le dernier paramètre est lié à un truc de la partie 2, l'ignorer ici
		form = testSquare(x, y, grid, defaultdict(set))
		if form != ".": # On a réussi à placer une forme
			grid[y][x] = form
			for d in dirs:
				_, dx, dy = d
				dx = x + dx
				dy = y + dy
				if testInGrid(grid, dx, dy) and grid[dy][dx] == ".":
					# On re-ajoute tous les points adjacent à notre position
					# Pour voir si maintenant on peut pas les traiter
					q.append((dx, dy))
	return grid



def calcCost(grid):
	totalCost = 0
	for y in rLen(grid):
		for x in rLen(grid[y]):
			val = grid[y][x]
			cost = mapCost[val]
			cost = cost * (1 + y + 1000*x)
			totalCost += cost
	return totalCost

def day9():
	grid = loadFileByLine(9, "")
	grid = [list(l) for l in grid]
	return calcCost(buildGrid(grid))

print(day9())

def buildGridPartTwo(grid):
	# OK.
	# Donc l'idée c'est, on n'envisage pas un "." si il appartient déjà au circuit connecté à notre point
	# Donc F7
	# 	   X.
	#      ..
	# En X, on peut pas aller à droite, parce que ça connecterait à un point déjà lié à notre ciruit
	# Donc on est obligé d'aller vers le bas, ce qui donne 
	# F7
	# |.
	# ..
	# Ainsi, je traque pour chaque point la "classe d'équivalence", c'est à dire tous les points auquel il est connecté
	# Et quand je l'examine pour le tracer, j'exclus les "." qui sont dans sa classe d'équivalence 
	eqMap = defaultdict(set)
	for y in rLen(grid):
		for x in rLen(grid[y]):
			# Init de la classe, avec chaque point lié à lui même par défaut
			pos = (x,y)
			eqMap[(x,y)].add(pos)

	# Puis, une fois ça fait, on relie les circuits
	for y in rLen(grid):
		for x in rLen(grid[y]):
			fuseFromVal(grid[y][x], x,	y, eqMap)
	seenDot = 1
	while seenDot > 0:
		seenDot = 0
		for y in rLen(grid):
			for x in rLen(grid[y]):
				if grid[y][x] != ".":
					continue
				form = testSquare(x, y, grid, eqMap)
				if form != ".":
					grid[y][x] = form
					fuseFromVal(form, x, y, eqMap)
					for pos in eqMap[(x,y)]:
						px, py = pos
				else:
					# C'est un point qu'on a pas modifié, donc on a pas fini
					seenDot += 1
		if seenDot == 2:
			# Triche super laide.
			# Si reste plus que 2 points, alors ils vont se voir chacun dans la même boucle et refuser de se placer
			# Je clear donc la map pour oublier ça, et les laisser se placer
			eqMap = defaultdict(set)
	return grid

# Pour un point, regarde sa forme et le connecte aux éléments adéquats
def fuseFromVal(val, x, y, eqMap):
	eq = eqMap[(x,y)]
	if val in toRight: # Il va vers le droite
		fuseEq(eq, eqMap[(x+1,y)], eqMap)
	if val in toLeft: # Vers la gauche, etc
		fuseEq(eq, eqMap[(x-1,y)], eqMap)
	if val in toDown:
		fuseEq(eq, eqMap[(x,y+1)], eqMap)
	if val in toUp:
		fuseEq(eq, eqMap[(x,y-1)], eqMap)

def fuseEq(eqA, eqB, eqMap):
	# Fusion des deux circuits, on ajoute tous les éléments
	eqA |= eqB
	for pos in eqA:
		# Et on met au jus chaque élément du nouveau circuit de leur circuit entier
		eqMap[pos] = eqA


def day9PartTwo():
	grid = loadFileByLine(9, "")
	grid = [list(l) for l in grid]
	grid = buildGrid(grid)
	return calcCost(buildGridPartTwo(grid))

print(day9PartTwo())
