# **************************************************************************** #
#                                                                              #
#                                                         :::      ::::::::    #
#    ft_achievement_tracker.py                          :+:      :+:    :+:    #
#                                                     +:+ +:+         +:+      #
#    By: asuarez <asuarez@student.42.fr>            +#+  +:+       +#+         #
#                                                 +#+#+#+#+#+   +#+            #
#    Created: 2026/12/05 18:21:48 by asuarez           #+#    #+#              #
#    Updated: 2026/12/07 16:04:24 by asuarez          ###   ########.fr        #
#                                                                              #
# **************************************************************************** #

'''
len(), print(), import random, random.*, set(), set.union(),
set.intersection(), set.difference()
sets are collections of UNIQUE items
[] list
() tuple
set() set
{} dict
so to declare a set is {"",""} a list ["",""] 
a tuple ("","") and a dic {"":, "":} value pairing
* unapcking operator
turns [a,b] into a b 
set() empty set because {} is a dic
Iterrables  those are iterables 
firs one is to take a set first the set is null 
so asset the set to player.achievements
then keep on making set/intersect with all other players 

Second is Onl achievements
Each players has ahcievements 
checked with all the others 
so either we make the set of all the other players 
achievements
And differ

or we do difer off all players and intersec but the current 
and intersect with is set

or we difer fora each one and the resulting sett

multiple ways 

run pytho3 on terminal   improt watever is needed and just help()
about the calass and _ <--
the simpler the better
know one fucntion that random genes and do most of it 

'''

import random

Achievements = {'Crafting Genius', 'Strategist', 'World Savior', 'Speed Runner', 'Survivor',
'Master Explorer', 'Treasure Hunter', 'Unstoppable', 'First Steps', 'Collector Supreme',
 'Untouchable', 'Sharp Mind', 'Boss Slayer'}

Players = ["Alex", "Bone", "Marrow", "Mardu", "Bridger"]

class Player:
	def __init__(self, name):
		self.name = name
		self.logros = set()
		for i in Achievements:
			if random.randint(0,10) < 6:
				self.logros.add(i)

PlayerList = []
for name in Players:
	player = Player(name)
	PlayerList.append(player)
	print(f"Player: {player.name} {player.logros}")

print(f"All distinc achievements : {Achievements}")



common = set()
for player in PlayerList:
	if common == set():
		common = player.logros
	else:
		common = set.intersection(common, player.logros)
print("Ez achievements:", common)

#for i in PlayerList:
#	other = []
#	for player in PlayerList:
#		if i != player:
#			other.append(player.logros)
#	other_Union = set.union(*other)
#	uniques = set.difference(i.logros, other_Union)
#	print(f"{i} uniques : {uniques}")

for player in PlayerList:
	others = set()
	for i in PlayerList:
		if player != i:
			others = others.union(i.logros)
	Only = player.logros.difference(others)
	print(f"Only {player.name} has: {Only}")
	
for i in PlayerList:
	missing = Achievements.difference(i.logros)
	print(f"{i.name} is missing {missing}")

