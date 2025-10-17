import random as rnd, time

name = "User"
class comp:
	def __init__(self):
		# BABA variables
		self.n1 = None
		self.n2 = None
		# Notepad variables
		self.notes = []
		
		password = input("Please type the password.\n")
		if password == selectpass:
			self.startos()
		else:
			print("ERROR: SCRIPT MISUSE, NOTE: 'Please do not attempt to break in the device.")
			return
	def apps(self):
		print("""
		APPS AVALIABLE:


BABA

# = = = = = = = = = = #

Dice Roll

# = = = = = = = = = = #

Guesser

# = = = = = = = = = = #

Bnana

Notepad
		""")
		app=input("Please select an app to open.\n")
		if app.lower() == "baba":
			self.baba()
		elif app.lower() == "dice" or app.lower() == "dice roll":
			self.dice()
		elif app.lower() == "guesser":
			self.guesser()
		elif app.lower() == "notepad":
			self.notepad()
		elif app.lower() == "bnana":
			self.image()
		else:
			print("Invalid app.\n")
			self.apps()
	def startos(self):
		print("""
🟥🟥🟥🟨🟨🟨🟥🟥🟥
🟥🟧🟧🟧🟧🟧🟧🟧🟥
🟥🟧🟨🟧🟧🟧🟨🟧🟥
🟨🟧🟨🟨🟧🟧🟨🟧🟨
🟨🟧🟨🟧🟨🟧🟨🟧🟨
🟨🟧🟨🟧🟧🟨🟨🟧🟨
🟥🟧🟨🟧🟧🟧🟨🟧🟥
🟥🟧🟧🟧🟧🟧🟧🟧🟥
🟥🟥🟥🟨🟨🟨🟥🟥🟥
NexOS
V 1.6.5
		""")
		print(f"\nWelcome [{name}]")
		self.apps()
		
	# BABA
	def unc(self):
		definer = self.typ
		if "233" in definer:
			return "dda"
		elif "888822" in definer:
			return "bus"
		elif "6888555" in definer:
			return "lum"
		elif "34449" in definer:
			return "vid"
		else:
			print("INVALID")
	def baba(self):
		print("""\n
🟧🟧🟧🟨🟨🟨🟧🟧🟧
🟧🟥🟥🟨🟨🟥🟥🟥🟧
🟧🟨🟥🟨🟨🟥🟨🟥🟧
🟨🟥🟥🟥🟨🟥🟥🟥🟨
🟨🟨🟨🟨🟨🟨🟨🟨🟨
🟨🟥🟥🟥🟨🟥🟥🟨🟨
🟧🟥🟨🟥🟨🟨🟥🟨🟧
🟧🟥🟥🟥🟨🟥🟥🟥🟧
🟧🟧🟧🟨🟨🟨🟧🟧🟧
🅱️🅰️🅱️🅰️
		""")
		print("""
dec

2 abc
3 def
4 ghi
5 jkl
6 mno
7 pqr
8 stu
9 vwx
0 yz
	""")
		sure=input("Are you sure of this app? (Y/N)\n")
		if sure.lower()=="y":
			pass
		else:
			print("\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n")
			self.startos()
			return
		self.n1=int(input("3334447778|886688862233777: "))
		self.n2=int(input("833222666|6636688862233777: "))
		self.typ = None
		mode=input("6|6663|33: ")
		if mode == "23|3" or mode == "233":
			self.typ = "233"
		elif mode == "8|88822" or mode == "888822":
			self.typ = "888822"
		elif mode == "6888555":
			self.typ = "6888555"
		elif mode == "34449":
			self.typ = "34449"
		else:
			print("ERROR: SCRIPT MISUSE, NOTE: 'You have writed the math incorrectly, this app uses a specific font.'")
			self.startos()
			return
		print("Res: ", self.define())
		time.sleep(6)
		print("\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n")
		self.startos()
		return
	def define(self):
		mode = int(self.typ)
		dec = self.unc()
		if mode == 233 or dec == "dda":
			return int(self.n1 + self.n2)
		elif mode == 888822 or dec == "bus":
			return int(self.n1 - self.n2)
		elif mode == 6888555 or dec == "lum":
			return int(self.n1 * self.n2)
		elif mode == 34449 or dec == "vid":
			return int(-self.n1 / self.n2)
	def dice(self):
		print("""
⬜⬜⬜⬜⬜⬜⬜⬜⬜
⬜⬛⬛⬜⬜⬜⬛⬛⬜
⬜⬜⬜⬜⬜⬜⬜⬜⬜
⬜⬜⬜⬜⬜⬜⬜⬜⬜
⬜⬛⬛⬜⬜⬜⬛⬛⬜
⬜⬜⬜⬜⬜⬜⬜⬜⬜
⬜⬜⬜⬜⬜⬜⬜⬜⬜
⬜⬛⬛⬜⬜⬜⬛⬛⬜
⬜⬜⬜⬜⬜⬜⬜⬜⬜

		""")
		sure=input("Are you sure of this app? (Y/N)\n")
		if sure.lower()=="y":
			pass
		else:
			print("\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n")
			self.startos()
			return
		dice=int(input("How many dice?\n"))
		lim=int(input("What is the limit for each dice?\n"))
		if lim > 20:
			print("Whoa! easy there! we dont have that type of dice! ill pick it for you.")
			lim = rnd.randint(1, 20)
		if dice > 20:
			print("Whoa! easy there! we dont have that many dice! ill pick it for you.")
			dice = rnd.randint(1, 20)
		time.sleep(2)
		print("Rolling dice!")
		time.sleep(1)
		print(". . .")
		time.sleep(4)
		print("You got: ")
		total = 0
		for i in range(dice):
			time.sleep(1)
			res=rnd.randint(1, lim)
			print(f"Dice {i+1}: ", res)
			total += res
		print("Counting...")
		time.sleep(2)
		print("\nYou got a total of",total,"!")
		time.sleep(6)
		print("See you later!")
		self.startos()
		return
	def guesser(self):
		print("""
⬜⬜⬜⬜⬜⬜⬜⬜⬜
⬜⬜⬜⬛⬛⬛⬜⬜⬜
⬜⬜⬛⬜⬜⬜⬛⬜⬜
⬜⬜⬜⬜⬜⬜⬛⬜⬜
⬜⬜⬜⬜⬜⬜⬛⬜⬜
⬜⬜⬜⬜⬛⬛⬜⬜⬜
⬜⬜⬜⬜⬜⬜⬜⬜⬜
⬜⬜⬜⬜⬛⬜⬜⬜⬜
⬜⬜⬜⬜⬜⬜⬜⬜⬜
		""")
		sure=input("Are you sure of this app? (Y/N)\n")
		if sure.lower()=="y":
			pass
		else:
			print("\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n")
			self.startos()
			return
		
		print("Guess the number!")
		inp=int(input("Please insert a limit:\n"))
		print("Picking a number!")
		pick=rnd.randint(1,inp)
		time.sleep(1)
		print(". . .")
		time.sleep(4)
		print(f"Okay, guess it! (Tip: its around {pick+rnd.randint(-2,2)}!)")
		answer=int(input("Pick a number: "))
		if answer == pick:
			print("Wow you won!")
		elif answer < pick and answer > pick - 2:
			print("Aww... you almost had it!")
		elif answer > pick and answer < pick + 2:
			print("Aww... you almost had it!")
		else:
			print("Wrong!")
		time.sleep(2)
		print("The answer was...")
		time.sleep(1)
		print(pick,"!")
		time.sleep(6)
		print("See you later!")
		self.startos()
		return
	def notepad(self):
		print("""
🟫⬛🟫⬛🟫⬛🟫⬛🟫
⬜⬜⬜⬜⬜⬜⬜⬜⬜
⬜⬛⬛⬛⬛⬛⬛⬛⬜
⬜⬜⬜⬜⬜⬜⬜⬜⬜
⬜⬛⬛⬛⬛⬛⬛⬛⬜
⬜⬜⬜⬜⬜⬜⬜⬜⬜
⬜⬛⬛⬛⬛⬛⬛⬛⬜
⬜⬜⬜⬜⬜⬜⬜⬜⬜
⬜⬜⬜⬜⬜⬜⬜⬜⬜
Notepad
		""")
		sure=input("Are you sure of this app? (Y/N)\n")
		if sure.lower()=="y":
			pass
		else:
			print("\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n")
			self.startos()
			return
		act=True
		for obj in self.notes:
			print("// ",obj)
		while act:
			noter=input("|| ")
			if noter.lower() == "/srun":
				act=False
			if not noter.lower() == "/ctable" or noter.lower() == "/srun":
				self.notes.append(noter)
			else:
				self.notes = []
		self.startos()
		return
	def image(self):
		print("""
⬜⬜⬜⬜⬜⬜⬜⬜⬜
⬜⬜⬜⬜🟦⬜⬜⬜⬜
⬜⬜⬜🟦⬜🟦⬜⬜⬜
⬜⬜⬜⬜🟦⬜⬜⬜⬜
⬜🟦🟦🟦🟦🟦🟦🟦⬜
⬜⬜⬜⬜🟦⬜⬜⬜⬜
⬜⬜⬜⬜🟦⬜⬜⬜⬜
⬜⬜⬜🟦⬜🟦⬜⬜⬜
⬜⬜🟦⬜⬜⬜🟦⬜⬜
bnana
		""")
		sure=input("Are you sure of this app? (Y/N)\n")
		if sure.lower()=="y":
			pass
		else:
			print("\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n")
			self.startos()
			return
		print("Im very cool guy who will waste 10 secondss of your life")
		time.sleep(10)
		self.startos()
		return
		
selectpass="no"
comp()
