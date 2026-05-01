# tien-len-mien-nam-v2
It's not the card game anymore 🫡

# Introduction
In Vietnam, there is a card game called ["Tiến lên miền Nam"](https://github.com/iaminfinityiq/tien-len-mien-nam), which probably is the same as American's `President` game. But I made a second version based of the Vietnam war (it's not an exact 1-to-1 replica but you get the idea)

# Basic rules
The rules are explained right off the bat when you run the program. But to summarize, here are the key points:
1. The game is played by 2 players, one representing the liberation army (P1) and one representing the American army (P2)
2. The map you are going to play is on the map of Vietnam, specifically as follows: `Hanoi <=> Thanh Hoa <=> Hue <=> Dak Lak <=> Saigon`, where `P1` starts at Hanoi, and `P2` starts at Saigon
3. Each city has a tower. If you managed to destroy a tower that is not yours, you own it. At the start, `Hanoi` and `Thanh Hoa`'s towers are owned by `P1` and `Dak Lak` and `Saigon`'s towers are owned by `P2`. No one owns `Hue`'s tower at the start
4. If you are on a city that has your tower, you get to upgrade or heal yourself. Otherwise, you neither get to upgrade nor heal yourself, but you have a choice to attack the tower you are at. Additionally, if you are at a city that has your opponent's tower, you take damage
5. `P1`'s target is to destroy `Saigon`'s tower, and `P2`'s target is to destroy `Hanoi`'s tower. Whoever completes their target first wins

# Input system
This game is a terminal-based game, and is also played locally, not the window that needs graphics. So how do you actually play it? Three simple rules:
1. If you are prompted to press enter (message says `Press enter to continue...`), then do it
2. If the terminal tells you to input the player names (The terminal shows `P1:` or `P2:`), then type the players' names
3. If it is your turn, then type a number corresponding to the actions you are going to do. For example, consider this situation:
```
Player 1, you are at Hà Nội                                             HP: 10000/10000                                                         Damage: 100 HP
HP to max HP ratio: 100%
Poison damage: 10 HP                                                    Taking 0 HP/turn from poison.                                           
Currently, you can perform the following actions:
[1] Go to Thanh Hóa
[2] Increase 20% damage (100 -> 120)
[3] Increase 10% max HP (10000 -> 11000)
[4] Increase 50% heal amount (10 -> 15)
[5] Increase 20% poison damage (10 -> 12)

Please enter a number from 1 to 5 representing your choice:
```
Here, if you type `1` and press enter, then you go to `Thanh Hoa`, if you type `2` and press enter, then you increase 20% of your damage, and the logic goes on

# Ending
Hope you have a great experience (definitely not) playing this and good luck...
