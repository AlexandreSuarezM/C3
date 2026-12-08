# **************************************************************************** #
#                                                                              #
#                                                         :::      ::::::::    #
#    ft_data_stream.py                                  :+:      :+:    :+:    #
#                                                     +:+ +:+         +:+      #
#    By: asuarez <asuarez@student.42.fr>            +#+  +:+       +#+         #
#                                                 +#+#+#+#+#+   +#+            #
#    Created: 2026/12/08 16:40:10 by asuarez           #+#    #+#              #
#    Updated: 2026/12/08 17:32:28 by asuarez          ###   ########.fr        #
#                                                                              #
# **************************************************************************** #

#ext(), range(), len(), print(), import typing,typing.
#Generator, import random, random.*

'generators are a def that does yield instead of return'
'yield basically runs the  code up util de yield and keepts it there'
' for future iterations'
'empty list in python is False'
'Those are particularly usefull to slit'
'producing data from consuming data '
'No need to know the real amount of events each instance is ready to call'
'no try except needed since list is fixed and '

import random

players = ["Alice", "Bob", "Charlie", "David"]

actions = ["killed", "healed", "jumped", "collected"]

def gen_event():
    while True:
        name = random.choice(players)
        action = random.choice(actions)
        yield (name, action)

def consume_event(events):
    while events:
        event = random.choice(events)
        events.remove(event)
        yield event

event_generator = gen_event()

if __name__ == "__main__":
	for i in range(100):
		print(next(event_generator))