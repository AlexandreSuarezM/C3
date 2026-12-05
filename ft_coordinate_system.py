# **************************************************************************** #
#                                                                              #
#                                                         :::      ::::::::    #
#    ft_coordinate_system.py                            :+:      :+:    :+:    #
#                                                     +:+ +:+         +:+      #
#    By: asuarez <asuarez@student.42.fr>            +#+  +:+       +#+         #
#                                                 +#+#+#+#+#+   +#+            #
#    Created: 2026/12/05 15:39:16 by asuarez           #+#    #+#              #
#    Updated: 2026/12/05 18:39:21 by asuarez          ###   ########.fr        #
#                                                                              #
# **************************************************************************** #

'''
import math, math.sqrt(), input(), round(), print()

storing a 3-tuple

input () <- this is like scanf  (,,)
tuple is a inmutable list in python tuple 
we need kinda like split in libft using separator ,
Erm idk why but can figure how to take al in one 
so parse parse and cehck the ints 
'''
import math

def get_player_pos():
	cartesians = input("Position in format x,y,z:")
	FakeTuple = []
	FakeTuple2 = []
	num = ""
	
	for chars in cartesians:
		if chars == ',' :
			FakeTuple.append(num)
			num = ""
		else:
			num += chars
	FakeTuple.append(num)

	for i in FakeTuple:
		try:
			FakeTuple2.append(int(i))
		except ValueError:
			print("Invalid format x,y,z:", i)
			return get_player_pos()
	if len(FakeTuple2) == 3:
		return tuple(FakeTuple2)
	else:
		return get_player_pos()

def distance(start, end):
	res = 0
	for i in [0, 1, 2] :
		res += ((end[i] - start[i]) * (end[i] - start[i]))
	return math.sqrt(res)

'can the tuple wotrk with the list or jsut declar tuple = (0,0,0)'
coordinates = get_player_pos()
print(f"{coordinates}")
for i in coordinates:
	print("",i)
print(distance((0,0,0), coordinates))
coordinates2 = get_player_pos()
print(distance(coordinates, coordinates2 ))

	
	
	