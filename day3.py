from utils import *


def testSquare(grid, line, firstX, secondX):
	# On a deux coins sur la même ligne
	# On va aller voir les deux coins allignés sur les colonnes
	length = secondX - firstX
	if line + length >= len(grid):
		# Le carré sortirait de la grille, on peut stop
		return False
	cornerThree = grid[line + length][firstX] # Coin inférieur gauche
	cornerFour = grid[line + length][secondX] # Coin inférieur droit
	# Renvoie true si les deux autre coins sont des arbres
	return cornerThree == "#" and cornerFour == "#"

def day3():
	grid = loadFileByLine(3)
	res = 0
	for line in range(len(grid)):
		for firstX in range(len(grid[line])):
			if grid[line][firstX] == ".":
				# Pas un arbre, on passe au suivant
				continue
			for secondX in range(firstX + 1, len(grid[line])):
				# On cherche le coin supérieur droit
				# Si on en trouve un, on check les deux autre points
				if grid[line][secondX] == "#" and testSquare(grid, line, firstX, secondX):
					res += 1
	return res


def day3Partie2():
	grid = loadFileByLine(3)
	res = 0
	for firstY in range(len(grid)):
		for firstX in range(len(grid[firstY])):
			if grid[firstY][firstX] == ".":
				# Pas un arbre, on passe au suivant
				continue
			res += findRotatedSquares(grid, firstY, firstX)
	return res

def findRotatedSquares(grid, firstY, firstX):
	res = 0
	# On cherche le coin plus bas ou alligné et à droite
	# Il existe forcement au moins un, selon comment est tourné le carré
	for y in range(firstY, len(grid)): # On part de la même ligne
		for x in range(firstX + 1, len(grid[y])): # Et on regarde que les points à droite de l'initial
			# On a trouvé un autre arbre, checkons le reste
			if grid[y][x] == "#" and testRotatedSquare(grid, firstY, firstX, y, x):
				res += 1
	return res

def testRotatedSquare(grid, firstY, firstX, y, x):
	# Cette méthode suppose que le pointFirst et le second point se suivent dans le sens horaire.
	# I.E. si first est le coin en haut à gauche, second est en haut à droite.
	# Le fait de ne tester qu'un seul sens permet de ne pas avoir de doublon dans notre compte


	diffY, diffX = firstY - y, firstX - x # On prend le décalage en ligne et colonne entre nos deux coin
	cornerThree = (firstY + diffX, firstX - diffY) # Vu que c'est un carré, on peut en déduire les deux autres coin
	# Donc si entre coinUn et deux, on fait +3 ligne et +6 colonne (+3y, +6x)
	# Alors entre un et trois, on doit faire +6 ligne et -3 colonnes
	# Tracez le sur une grille, ça devient plus clair

	cornerFour = (y + diffX, x - diffY)
	if not testInGrid(grid, cornerThree[0], cornerThree[1]) or grid[cornerThree[0]][cornerThree[1]] == ".":
		return False
	if not testInGrid(grid, cornerFour[0], cornerFour[1]) or grid[cornerFour[0]][cornerFour[1]] == ".":
		return False
	return True

print(day3())
print(day3Partie2())