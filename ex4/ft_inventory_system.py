# **************************************************************************** #
#                                                                              #
#                                                         :::      ::::::::    #
#    ft_inventory_system.py                             :+:      :+:    :+:    #
#                                                     +:+ +:+         +:+      #
#    By: asuarez <asuarez@student.42.fr>            +#+  +:+       +#+         #
#                                                 +#+#+#+#+#+   +#+            #
#    Created: 2026/12/07 16:04:51 by asuarez           #+#    #+#              #
#    Updated: 2026/12/07 17:46:54 by asuarez          ###   ########.fr        #
#                                                                              #
# **************************************************************************** #

'Dictionries'
'What is it '
'Data pairing'
'How '
'Dic = {}'
'Dic = {"A": 12}'
'"its called dic because it has a corespondence of 2 pairings"'
'"kind like a definition and explication found in dictionaries"'
'<item_name>:<quantity>'
'Discart invalitd quantities'
'parsing one dictionty like y sword:1 potion:5 shield:2 armor:3 helmet:1 '
'sword:2 hello key:value'
'Mutable so to add just tipe'
'to remove .pop  removes key and returns value'
'or use del'
'Dictionay is an iterative item that has the keys'
'each key hass one value'

import sys

# sword:1 potion:5 shield:2 armor:3 helmet:1 sword:2 hello key:value
print("=== Inventory System Analysis ===")
Dict = {}



def get_args(arg: str)->list:
	Key_value = []
	while arg[i] != ':':
		Key_value[0] += arg[i]
		i += 1
	i += 1
	while True
		try:
			Key_value[1] += arg[i]
		except
			return Key_value




def isnum(num: str)->int:
	try:
		int(num)
	except ValueError:
		print("Invalid number of items")

def ft_inventory_system(inventory: str)->None:
Dict = {}
for args in sys.argv[2:]:
	entry = get_args(args)
	try:
		if entry[0] is in Dict.keys:
			print(f"Redundant item {entry[0]} discarting")
		else:
			Dict[entry[0]] = int(entry[1])
	except ValueError:
		print("Invalid number")
print("got inbentory: ", Dict)
invetory_list = list(Dict_Key)
print("item lsit", invetory_list)
val = 0
for i in Dict.value:
	val +=  Dict.value
for i in Dict.key
	val = Dict[i]/val
	print(f"Item {i} represents {val}")

print(f"Total items of the  {len(list)} possible  : {value}")


class ParseFail(Error):
	def __init__(self):
		super().__init__(self)
		if get args  fails on teh vlaue: key 


