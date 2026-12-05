# **************************************************************************** #
#                                                                              #
#                                                         :::      ::::::::    #
#    ft_command_quest.py                                :+:      :+:    :+:    #
#                                                     +:+ +:+         +:+      #
#    By: asuarez <asuarez@student.42.fr>            +#+  +:+       +#+         #
#                                                 +#+#+#+#+#+   +#+            #
#    Created: 2026/12/05 13:09:22 by asuarez           #+#    #+#              #
#    Updated: 2026/12/05 13:38:25 by asuarez          ###   ########.fr        #
#                                                                              #
# **************************************************************************** #

'''
import sys, sys.argv, len(), print()
list introduction
No need to state the variable tipe int a = 0 jsut a = 0
lists are 
list = ["list element 1 "," list ele 2 "," ... "]
this object is accecible via 
list[0] = list element 1 ...
 list[1:3] = [1, 2, 3] 
 list[2,4] = 2,3,4
 lsit[1:] = all lsit 
 a++ does not exist in pyjthon a + = 1 does 
 topic skip name well start on higer groud slicing or hardocde to name some
'''

import sys

print("=== Command Quest ===")
print("Program name :",sys.argv[0])
a = 1
for arg in sys.argv[1:]:
	print(f"Argument {a}: {arg}")
	a += 1
if a == 0:
	print("No extra args provided \nTotal args 1")
else:
	print("total args:", a)
