# **************************************************************************** #
#                                                                              #
#                                                         :::      ::::::::    #
#    ft_score_analytics.py                              :+:      :+:    :+:    #
#                                                     +:+ +:+         +:+      #
#    By: asuarez <asuarez@student.42.fr>            +#+  +:+       +#+         #
#                                                 +#+#+#+#+#+   +#+            #
#    Created: 2026/12/05 13:37:52 by asuarez           #+#    #+#              #
#    Updated: 2026/12/05 15:38:44 by asuarez          ###   ########.fr        #
#                                                                              #
# **************************************************************************** #

'''
import sys, sys.argv, len(), sum(), max(), min(), print()
se lists to store scores and try/except blocks to handle
invalid input gracefully
pandas :() 
indent is not like norminete now tight on left 
i would normally if len == 0 print and leave 
'''
'parse arguments and handle errors'
import sys
if 1 == len(sys.argv):
	print("No scores provided. Usage: python3 ft_score_analytics.py <score1> <score2>")
else:
	players = []
	points = 0
	for args in sys.argv[1:]:
		try:
			score = int(args)
			players.append(score)
			points += int(args)
		except ValueError as e:
			print(f"Score {args} is not a numbr ")
	if len(players) != 0:
		print("Players:", players)
		print("Total players", len(players))
		print("Total",points)
		print("Avg Score", points / len(players))
		print("Mvp", max(players))
		print("Nicetryer", min(players))
		print("score range", max(players) - min(players))
	else:
		print("No players")

