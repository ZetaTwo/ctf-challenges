import math
import scipy
from matplotlib import pyplot as plt
import wavefile
import numpy as np
import sys


print(''' ./createWavFile.py 0.3333 0 0.23 0 0.182 0 ''')

A =  float(sys.argv[1])
x  = int(sys.argv[2])

B =  float(sys.argv[3])
y  = int(sys.argv[2])

C =  float(sys.argv[5])
z  = int(sys.argv[2])


FRAMESIZE = 1024
SAMPLERATE = 50

def createSine(freq, multiplier=1, samplerate=SAMPLERATE):
	for x in range(FRAMESIZE):
		t = x/samplerate
		yield multiplier*math.sin((freq*(2*math.pi)) * t)

def samplesToIdxVel(samples):
	l = list(map(abs, scipy.fft(samples)))
	plt.plot(list(range(len(l))), l,'+-')
	plt.show()


res = []

#for INDEX,MULTIPLIER, OFFSET in [(-8,A,x),(-7,B,y),(-6,C,z)]:
for INDEX,MULTIPLIER, OFFSET in [(-7,B,y),(-6,C,z)]:


	ftarget = 440 * 2**((INDEX-69)/12)
	print(f"Target freq for index {INDEX} is {ftarget}Hz")


	ttarget = 1/ftarget

	T = FRAMESIZE/SAMPLERATE

	iF = (OFFSET+int(T/ttarget))/T

	print(f"Closest freq at rate {SAMPLERATE}Hz is {iF}Hz")


	def writeList(w, l):
		w.write(np.array(l).reshape((1,len(l))))


	l = list(createSine(iF, MULTIPLIER))
	res += [l]

wavdata = list(sum(t) for t in zip(*res))

w = wavefile.wavefile.WaveWriter('test.wav', samplerate=SAMPLERATE, format=65538)
writeList(w,wavdata)
w.close()

#samplesToIdxVel(tones)

