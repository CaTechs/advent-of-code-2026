from utils import *
import math
from collections import deque

def doAction(val, action):
	type, op = action
	if type == "oct":
		res = doOct(val)
	if type == "bksp":
		res = doBack(val)
	if type == "*":
		res = doMul(val, op)
	if type == "/":
		res = doDiv(val, op)
	if type == "app":
		res = doAppend(val, op)
	if type == "->":
		res = doReplace(val, op)
	if res >= 10000: # Sécurité de la partie 2
		return val
	return res

def doOct(val):
	# oct rajoute un 0o devant pour signaler que c'est une string octale
	# Je le retire donc
	return int(oct(val)[2:])
	# L'instruction est de le transformer en base 8, donc 8 devient 10, 16 -> 20
	# 20 devient 24 (16 + 4)

def doBack(val):
	# Retirer le chiffre des unités, ça revient à diviser par 10 et arrondir
	return val // 10

def doAppend(val, app):
	return val * 10 + app

def doMul(val, mul):
	return val * mul

def doDiv(val, div):
	return val // div

def doReplace(val, r):
	fro, to = r
	return int(str(val).replace(fro, to))



def generateAction():
	line = loadFile(5).split(" ") # Je sépare la ligne sur les espaces
	res = []
	for a in line:
		a = a[1:-1] # Je retire les crochets
		if a == "oct":
			res.append(("oct", 0))
		elif a == "bksp":
			res.append(("bksp", 0))
		elif a[0] == "*" or a[0] == "/":
			res.append((a[0], int(a[1:])))
		elif "-" in a:
			f,t = a.split("->")
			res.append(("->", (f,t)))
		else:
			res.append(("app", int(a)))
	return res

def day5():
	actions = generateAction()
	vals = set() # Un set, c'est une collection d'élément où chacun doit être unique
	# Cela m'assure que je n'insère jamais deux fois le même nombre dedans

	vals.add(0)
	totVals = set() 
	for _ in range(3): # Pour boucler 3 fois
		newVals = set() # Le set des nouveau nombres, qu'on va vouloir explorer à la prochaine boucle
		for v in vals:
			for a in actions:
				newV = doAction(v, a)
				newVals.add(newV)
		vals = newVals
		totVals |= vals # J'ajoute les éléments nouveaux à la liste finale
	return sum(totVals)

def day5Part2():
	actions = generateAction()
	q = deque() # C'est une queue, une file d'attente. Les éléments sortent dans l'ordre où ils sont entrés
	q.append(0) # On commence donc à 0
	seen = set()
	seen.add(0)
	while len(q) > 0: # Tant qu'on a pas vidé la queue, on la dépile
		val = q.popleft()
		for a in actions:
			newV = doAction(val, a)
			if newV not in seen: # On connait pas encore ce nombre, on va vouloir explorer depuis
				seen.add(newV)
				q.append(newV)
	return sum(seen) # Et on somme tous les nombres vus

print(day5())
print(day5Part2())