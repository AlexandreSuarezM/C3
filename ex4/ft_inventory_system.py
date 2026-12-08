# **************************************************************************** #
#                                                                              #
#                                                         :::      ::::::::    #
#    ft_inventory_system.py                             :+:      :+:    :+:    #
#                                                     +:+ +:+         +:+      #
#    By: asuarez <asuarez@student.42.fr>            +#+  +:+       +#+         #
#                                                 +#+#+#+#+#+   +#+            #
#    Created: 2026/12/07 16:04:51 by asuarez           #+#    #+#              #
#    Updated: 2026/12/08 18:02:43 by asuarez          ###   ########.fr        #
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

print("=== Inventory System Analysis ===")
Dict = {}

class ParseFail(Exception):
	pass

def get_args(arg: str)->list:
	Key_Value = []
	Key = ""
	Value = ""
	i = 0
	try:
		while arg[i] != ':':
			Key += arg[i]
			i += 1
		i += 1
		Key_Value.append(Key)
	except ParseFail("Fail on the value no Dict"):
	while True:
		try:
			Value[1] += arg[i]
			i += 1
		except("Fail on value no Dict"):
			Key_Value.append(Value)
			return Key_value
	
def isnum(num: str)->int:
	try:
		int(num)
	except ValueError:
		print("Invalid number of items")

def ft_inventory_system(inventory: str)->None:
	Dict = {}
	for args in sys.argv[1:]:
	entry = get_args(args)
	try:
		if entry[0] is in Dict.keys:
			print(f"Redundant item {entry[0]} discarting")
		else:
			Dict[entry[0]] = int(entry[1])
	except ValueError:
		print("Invalid number")
		
print("got inbentory: ", Dict)
invetory_list = list(Dict.Keys())
print("item lsit", invetory_list)
val = 0
for i in Dict.value:
	val +=  Dict.value
for i in Dict.key
	val = Dict[i]/val
	print(f"Item {i} represents {val}")

print(f"Total items of the  {len(list)} possible  : {value}")


if __name__ ==  "__main__":

	