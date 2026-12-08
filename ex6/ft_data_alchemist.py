# **************************************************************************** #
#                                                                              #
#                                                         :::      ::::::::    #
#    ft_data_alchemist.py                               :+:      :+:    :+:    #
#                                                     +:+ +:+         +:+      #
#    By: asuarez <asuarez@student.42.fr>            +#+  +:+       +#+         #
#                                                 +#+#+#+#+#+   +#+            #
#    Created: 2026/12/08 17:50:33 by asuarez           #+#    #+#              #
#    Updated: 2026/12/08 18:04:22 by asuarez          ###   ########.fr        #
#                                                                              #
# **************************************************************************** #

'comprehensions  are just a reexpresion '
"""
list = []
for i in list:
	i = i.capitalize()

is the same has 

[i.capitalize() for i in list]

works for every iterable 
# List comprehension
a = [n for n in numbers]

# Set comprehension
b = {n for n in numbers}

# Dictionary comprehension
c = {n: n * 2 for n in numbers}

"""

import random

print("=== Game Data Alchemist ===")
players = ["Alice", "bob", "Charlie", "dylan", "Emma", "Gregory", "john", "kevin", "Liam"]
print("Initial list of players:", players)
capitalized_players = [name.capitalize() for name in players]
print("New list with all names capitalized:", capitalized_players)
original_capitalized = [name for name in players if name == name.capitalize()]
print("New list of capitalized names only:", original_capitalized)
scores = {name: random.randint(0, 1000) for name in capitalized_players}
print("Score dict:", scores)
average = sum(scores.values()) / len(scores)
print("Score average is", round(average, 2))
high_scores = {name: score for name, score in scores.items() if score > average}
print("High scores:", high_scores)




