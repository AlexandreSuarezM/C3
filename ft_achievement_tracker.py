# **************************************************************************** #
#                                                                              #
#                                                         :::      ::::::::    #
#    ft_achievement_tracker.py                          :+:      :+:    :+:    #
#                                                     +:+ +:+         +:+      #
#    By: asuarez <asuarez@student.42.fr>            +#+  +:+       +#+         #
#                                                 +#+#+#+#+#+   +#+            #
#    Created: 2026/12/05 18:21:48 by asuarez           #+#    #+#              #
#    Updated: 2026/12/05 19:38:18 by asuarez          ###   ########.fr        #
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
'''

import random

Achievements = {'Crafting Genius', 'Strategist', 'World Savior', 'Speed Runner', 'Survivor',
'Master Explorer', 'Treasure Hunter', 'Unstoppable', 'First Steps', 'Collector Supreme',
 'Untouchable', 'Sharp Mind', 'Boss Slayer'}

Players = ["Alex", "Bone", "Marrow", "Mardu", "Bridger"]

class Player:
	def __init__(self, name):
		self.name = name
		number = random.randint(6, len(Achievements))
		self.logros = set(random.choices(Achievements, k=number))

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

for i in PlayerList:
	other = []
	for player in PlayerList:
		if i != player:
			other.append(player.logros)
	other_Union = set.union(*other)
	uniques = set.difference(i.logros, other_Union)
	print(f"{i} uniques : {uniques}")

	
for i in PlayerList:
	missing = set.difference(Achievements, i.logros)
	print(f"{i.name} is missing {missing}")

