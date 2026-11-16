import random

with open('/usr/share/dict/words', 'r') as f:
	words = list(map(lambda x: x.strip(), f.read().split('\n')))

words = words[100:]

with open('passwords.txt', 'w') as f:
	for i in range(1000000):
		username = ''.join([chr(random.randint(ord('a'), ord('z'))) for i in range(8)])
		password = '_'.join([random.choice(words) for i in range(4)])
		f.write(username + "\t" + password + "\n")

		if i == 645321:
			f.write("carlsven\tsuper_hemligt_losenord_1991\n")