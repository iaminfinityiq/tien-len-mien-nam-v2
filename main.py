# tiến lên miền nam 2 💀

from os import system
from sys import exit

def cls():
	system("clear") # compatible for my Pydroid on Android lol

def petc():
	input("Press Enter to continue...")

class Player:
	def __init__(self, id, name):
		self.name = name
		self.hp = 10000
		self.max_hp = 10000
		self.strength = 100
		self.poison_damage = 10
		self.poisoned_damage = 0
		self.id = id
		self.heal_amount = 10
		self.in_home_tower = 0
		self.death_time = 0

class City:
	def __init__(self, name, players=None, tower_owner=None):
		self.name = name
		self.players = [] if players is None else players
		self.tower_owner = tower_owner
		self.hp = 100000
		self.strength = 1000
		self.poisoned_damage = 0
		self.who_poisoned_last = None

class Option:
	def __init__(self, name, map, player_idx, action):
		self.name = name
		self.map = map
		self.player_idx = player_idx
		self.action = action
	
	def do(self):
		self.action(self.map, self.player_idx)

def move_forward(map, player_idx):
	map.map[map.at[player_idx]+1].players += [map.players[player_idx]]
	map.map[map.at[player_idx]].players.remove(map.players[player_idx])
	map.at[player_idx] += 1
	print(f"You have moved to {map.map[map.at[player_idx]].name}")
	petc()

def move_backward(map, player_idx):
	map.map[map.at[player_idx]-1].players += [map.players[player_idx]]
	map.map[map.at[player_idx]].players.remove(map.players[player_idx])
	map.at[player_idx] -= 1
	print(f"You have moved to {map.map[map.at[player_idx]].name}")
	petc()

def heal(map, player_idx):
	old = map.players[player_idx].hp
	map.players[player_idx].hp += map.players[player_idx].heal_amount
	map.players[player_idx].hp = min(map.players[player_idx].hp, map.players[player_idx].max_hp)
	print(f"You have healed {map.players[player_idx].hp - old} HP")
	petc()

def increase_strength(map, player_idx):
	old = map.players[player_idx].strength
	map.players[player_idx].strength *= 1.2
	map.players[player_idx].strength = int(map.players[player_idx].strength)
	print(f"You have gained {map.players[player_idx].strength - old} damage")
	petc()

def increase_max_hp(map, player_idx):
	old = map.players[player_idx].max_hp
	map.players[player_idx].max_hp *= 1.1
	map.players[player_idx].max_hp = int(map.players[player_idx].max_hp)
	ratio = map.players[player_idx].hp/old
	map.players[player_idx].hp = int(map.players[player_idx].max_hp*ratio)
	print(f"Your max HP has increased from {old} to {map.players[player_idx].max_hp}")
	petc()

def increase_heal_amount(map, player_idx):
	old = map.players[player_idx].heal_amount
	map.players[player_idx].heal_amount *= 1.5
	map.players[player_idx].heal_amount = int(map.players[player_idx].heal_amount)
	print(f"You can now heal from {old} to {map.players[player_idx].heal_amount} HP")
	petc()

def increase_poison_damage(map, player_idx):
	old = map.players[player_idx].poison_damage
	map.players[player_idx].poison_damage *= 1.2
	map.players[player_idx].poison_damage = int(map.players[player_idx].poison_damage)
	print(f"You have gained {map.players[player_idx].poison_damage - old} poison damage")
	petc()

def kim_jong_un_button(map, player_idx):
	map.map[map.at[1-player_idx]].hp //= 2
	map.players[1-player_idx].hp //= 2
	if map.at[player_idx] == map.at[1-player_idx]:
		map.players[player_idx].hp //= 2
	
	print(f"You have bombed {map.map[map.at[1-player_idx]].name}")
	petc()
	if map.players[player_idx].hp <= 0:
		map.players[player_idx].death_time = 10
		print(f"{map.players[player_idx].name}, you have harmed yourself")
		petc()
	
	if map.players[1-player_idx].hp <= 0:
		map.players[1-player_idx].death_time = 10
		print(f"{map.players[1-player_idx].name}, staying in a safe place for too long is harmful to yourself")
		petc()
	
	if map.map[map.at[1-player_idx]].hp <= 0:
		if map.at[player_idx] == 0:
			print(f"Hanoi Tower has been destroyed! {map.players[1].name} has won!")
			exit(0)
		elif map.at[player_idx] == 4:
			print(f"Saigon Tower has been destroyed! {map.players[0].name} has won!")
			exit(0)
		
		map.map[map.at[1-player_idx]].hp = 100000
		map.map[map.at[1-player_idx]].tower_owner = map.players[player_idx].id
		print(f"{map.players[1-player_idx].name}, {map.map[map.at[1-player_idx]].name} is no longer yours")
		petc()
		print(f"{map.players[player_idx].name}, {map.map[map.at[1-player_idx]].name} is now yours")
		petc()

def attack(map, player_idx):
	map.players[1-player_idx].hp -= map.players[player_idx].strength
	if map.players[1-player_idx].hp <= 0:
		map.players[1-player_idx].hp = 0
		map.players[1-player_idx].death_time = 10
		print(f"{map.players[player_idx].name} has beaten {map.players[1-player_idx].name} to death")
	else:
		print(f"You have successfully attacked {map.players[1-player_idx].name}")
	
	petc()

def poison(map, player_idx):
	map.players[1-player_idx].poisoned_damage += map.players[player_idx].poison_damage
	print(f"You have successfully poisoned {map.players[1-player_idx].name}")
	petc()

def attack_tower(map, player_idx):
	map.map[map.at[player_idx]].hp -= map.players[player_idx].strength
	if map.map[map.at[player_idx]].hp <= 0:
		if map.at[player_idx] == 0:
			print(f"Hanoi Tower has been destroyed! {map.players[1].name} has won!")
			exit(0)
		elif map.at[player_idx] == 4:
			print(f"Saigon Tower has been destroyed! {map.players[0].name} has won!")
			exit(0)
		old = map.map[map.at[player_idx]].tower_owner
		map.map[map.at[player_idx]].hp = 100000
		map.map[map.at[player_idx]].tower_owner = map.players[player_idx].id
		if old is not None:
			print(f"{map.players[1-player_idx].name}, {map.map[map.at[player_idx]].name} is no longer yours")
			petc()
		
		print(f"{map.players[player_idx].name}, you have captured {map.map[map.at[player_idx]].name}")
		petc()
		return
	
	print(f"You have successfully attacked the tower of {map.map[map.at[player_idx]].name}")
	petc()

def poison_tower(map, player_idx):
	map.map[map.at[player_idx]].poisoned_damage += map.players[player_idx].poison_damage
	map.map[map.at[player_idx]].who_poisoned_last = map.players[player_idx].id
	print(f"You have successfully poisoned the tower of {map.map[map.at[player_idx]].name}")
	petc()

class Map:
	def __init__(self, p1, p2):
		self.players = (p1, p2)
		self.map = (City("Hà Nội", [self.players[0]], 1), City("Thanh Hóa", tower_owner=1), City("Huế"), City("Đắk Lắk", tower_owner=2), City("Sài Gòn", [self.players[1]], 2))
		self.at = [0, 4]
		self.turn = 0
	
	def before_turn(self):
		cls()
		if self.players[0].death_time == 0:
			self.players[0].hp -= self.players[0].poisoned_damage
			if self.players[0].hp <= 0:
				self.players[0].hp = 0
				self.players[0].death_time = 10
				print(f"{self.players[0].name} has died from poisoning")
				petc()
		else:
			self.players[0].death_time -= 1
			if self.players[0].death_time == 0:
				self.players[0].hp = self.players[0].max_hp
				self.players[0].in_home_tower = 0
				self.map[self.at[0]].players.remove(self.players[0])
				self.at[0] = 0
				self.map[0].players += [self.players[0]]
				print(f"{self.players[0].name}, you have been revived")
				petc()
		
		if self.players[1].death_time == 0:
			self.players[1].hp -= self.players[1].poisoned_damage
			if self.players[1].hp <= 0:
				self.players[1].hp = 0
				self.players[1].death_time = 10
				print(f"{self.players[1].name} has died from poisoning")
				petc()
		else:
			self.players[1].death_time -= 1
			if self.players[1].death_time == 0:
				self.players[1].hp = self.players[1].max_hp
				self.players[1].in_home_tower = 0
				self.map[self.at[1]].players.remove(self.players[1])
				self.at[1] = 4
				self.map[4].players += [self.players[1]]
				print(f"{self.players[1].name}, you have been revived")
				petc()
		
		for city in self.map:
			city.hp -= city.poisoned_damage
			if city.hp <= 0:
				if city.name == "Hà Nội":
					print(f"Hanoi Tower has been destroyed! {self.players[1].name} has won!")
					exit(0)
				elif city.name == "Sài Gòn":
					print(f"Saigon Tower has been destroyed! {self.players[0].name} has won!")
					exit(0)
				
				city.hp = 100000
				old = city.tower_owner
				city.tower_owner = city.who_poisoned_last
				if old == city.tower_owner:
					city.tower_owner = None
					if old == self.players[0].id:
						print(f"{self.players[0].name}, {city.name} is no longer yours")
						petc()
						cls()
					elif old == self.players[1].id:
						print(f"{self.players[1].name}, {city.name} is no longer yours")
						petc()
						cls()
				else:
					if old == self.players[0].id:
						print(f"{self.players[0].name}, {city.name} is no longer yours")
						petc()
						cls()
					elif old == self.players[1].id:
						print(f"{self.players[1].name}, {city.name} is no longer yours")
						petc()
						cls()
					
					if city.tower_owner == self.players[0].id:
						print(f"{self.players[0].name}, {city.name} is now yours")
						petc()
						cls()
					elif city.tower_owner == self.players[1].id:
						print(f"{self.players[1].name}, {city.name} is now yours")
						petc()
						cls()
			elif city.tower_owner is not None:
				for player in city.players:
					if player.id != city.tower_owner and player.death_time == 0:
						player.hp -= city.strength
						if player.hp <= 0:
							player.hp = 0
							player.death_time = 10
							print(f"{player.name}, you have died because {city.name}'s tower attacked you")
							petc()
		
		for i in range(2):
			if self.map[self.at[i]].tower_owner == self.players[i].id:
				self.players[i].in_home_tower += 1
			else:
				self.players[i].in_home_tower = 0
	
	def perform_turn(self):
		player = self.players[self.turn]
		
		cls()
		print(f"It is {player.name}'s turn, hand the device to them")
		petc()
		
		while True:
			cls()
			if player.death_time > 0:
				print(f"{player.name}, you are currently dead. Wait a while to be revived")
				petc()
				break
			
			city = self.map[self.at[self.turn]]
			print(f"""{player.name}, you are at {city.name}
HP: {player.hp}/{player.max_hp}
Damage: {player.strength} HP
HP to max HP ratio: {int(player.hp/player.max_hp*100)}%
Poison damage: {player.poison_damage} HP
Taking {player.poisoned_damage} HP/turn from poison.

Currently, you can perform the following actions:""")
			options = []
			if self.turn == 0:
				if self.at[self.turn] < 4:
					options += [Option(f"Go to {self.map[self.at[self.turn]+1].name}", self, self.turn, move_forward)]
				
				if self.at[self.turn] > 0:
					options += [Option(f"Go back to {self.map[self.at[self.turn]-1].name}", self, self.turn, move_backward)]
			else:
				if self.at[self.turn] > 0:
					options += [Option(f"Go to {self.map[self.at[self.turn]-1].name}", self, self.turn, move_backward)]
					
				if self.at[self.turn] < 4:
					options += [Option(f"Go back to {self.map[self.at[self.turn]+1].name}", self, self.turn, move_forward)]
			
			if city.tower_owner == player.id:
				if player.hp < player.max_hp:
					options += [Option(f"Heal ({player.hp} -> {min(player.hp + player.heal_amount, player.max_hp)})", self, self.turn, heal)]
				
				options += [Option(f"Increase 20% damage ({player.strength} -> {int(player.strength*1.2)})", self, self.turn, increase_strength)]
				options += [Option(f"Increase 10% max HP ({player.max_hp} -> {int(player.max_hp*1.1)})", self, self.turn, increase_max_hp)]
				options += [Option(f"Increase 50% heal amount ({player.heal_amount} -> {int(player.heal_amount*1.5)})", self, self.turn, increase_heal_amount)]
				options += [Option(f"Increase 20% poison damage ({player.poison_damage} -> {int(player.poison_damage*1.2)})", self, self.turn, increase_poison_damage)]
			else:
				options += [Option(f"Destroy tower ({city.hp} -> {max(city.hp - player.strength, 0)})", self, self.turn, attack_tower)]
				options += [Option(f"Poison tower ({city.poisoned_damage} -> {city.poisoned_damage + player.poison_damage})", self, self.turn, poison_tower)]
			
			if self.players[1-self.turn].in_home_tower >= 10 and self.players[1-self.turn].death_time == 0:
				options += [Option(f"Kim Jong Un Button ({self.players[1-self.turn].name} has been in their own tower city for {self.players[1-self.turn].in_home_tower} consecutive turns)", self, self.turn, kim_jong_un_button)]
			
			if self.at[0] == self.at[1] and self.players[1-self.turn].death_time == 0:
				options += [Option(f"Attack opponent ({self.players[1-self.turn].hp} -> {max(self.players[1-self.turn].hp-player.strength, 0)})", self, self.turn, attack)]
				options += [Option(f"Poison opponent ({self.players[1-self.turn].poisoned_damage} -> {self.players[1-self.turn].poisoned_damage+self.players[self.turn].poison_damage})", self, self.turn, poison)]
			
			for i, option in enumerate(options):
				print(f"[{i+1}] {option.name}")
			
			try:
				choice = int(input(f"\nPlease enter a number from 1 to {len(options)} representing your choice: ").strip())
				if choice <= 0 or choice > len(options):
					print("Invalid number!")
					petc()
					continue
				
				options[choice-1].do()
				break
			except Exception as e:
				print("Invalid number!")
				petc()
				continue
		
		self.turn = 1 - self.turn
		
print("Welcome to the game Tiến lên miền Nam. Before playing, we will explain the rules.")
petc()

cls()
print("First of all, this game is played by 2 people...")
petc()

cls()
print("First of all, this game is played by 2 people...")
p1 = input("P1: ")
p2 = input("P2: ")
petc()

cls()
print(f"""This game will be played on the map of Vietnam, specifically as follows:
Hanoi <=> Thanh Hoa <=> Hue <=> Dak Lak <=> Saigon
(P1)                                         (P2)

The player representing the liberation army ({p1}) will start in Hanoi and the player representing the American forces, aka the Cali gang ({p2}) will start in Saigon""")
petc()

cls()
print(f"The territories of Hanoi and Thanh Hoa are {p1}'s towers, and the territories of Dak Lak and Saigon are {p2}'s towers. The tower of Hue is not yet owned by anyone")
petc()

cls()
print("""During your turn, there will be three scenarios:
1. In a territory with your own tower
2. In a territory with the opponent's tower
3. In a territory where the tower belongs to neither side""")
petc()

cls()
print("If you are in a territory with your own tower, you can also choose to increase your strength and other attributes")
petc()

cls()
print("If you are in a territory with the opponent's tower, at the start of your turn, you will lose HP. But you will also have the option to capture the opponent's tower")
petc()

cls()
print("And if you are in a territory with an unowned tower, you will not lose HP nor heal, but you have the option to capture that tower")
petc()

cls()
print("The goal for both sides is to capture Hanoi or Saigon")
petc()

cls()
print("Good luck...")
petc()

quan_giai_phong = Player(1, p1)
quan_cali = Player(2, p2)

map = Map(quan_giai_phong, quan_cali)
while True:
	map.before_turn()
	map.perform_turn()
