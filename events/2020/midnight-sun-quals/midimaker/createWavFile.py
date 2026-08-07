import math
import scipy
from matplotlib import pyplot as plt
import wavefile
import numpy as np

def createSine(freq, samplerate=44100, N=1024):
	for x in range(N):
		t = x/samplerate
		yield math.sin((freq*(2*math.pi)) * t)

def samplesToIdxVel(samples):
	l = list(map(abs, scipy.fft(samples)))
	plt.plot(list(range(len(l))), l,'+-')
	plt.show()

'''
l = list(range(1024*8))
l[100] = 1
l[-100] = 1
s2 = scipy.ifft(l)
plt.plot(list(range(len(s2))), s2,'+-')
plt.show()
'''

iF = (44100/int(44100/440))
iF2 = (44100/int(44100/(440*((2**(1/12))**4))))

print(44100 / iF)
print(44100 / iF2)

def writeList(w, l):
	l = list(l)
	w.write(np.array(l).reshape((1,len(l))))

w = wavefile.wavefile.WaveWriter('test.wav', samplerate=44100, format=65538)
writeList(w, createSine(iF))
tones = list((a+b)/2 for a,b in zip(createSine(iF), createSine(iF2)))
writeList(w, tones)
writeList(w, createSine(iF2))
w.close()

#samplesToIdxVel(tones)

