import pyaudio
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

#audio settings
CHUNK = 1024 #no of audio samples
FORMAT = pyaudio.paInt16
CHANNELS = 1  #mono audio
RATE = 44100      

#init pyaudio
p = pyaudio.PyAudio()
stream = p.open(format=FORMAT,
                channels=CHANNELS,
                rate=RATE,
                input=True,
                frames_per_buffer=CHUNK)

#plot init
fig, ax = plt.subplots()
x = np.arange(0, CHUNK)
bar_container = ax.bar(x, np.zeros(CHUNK), width=1.0)
ax.set_ylim(0, 5000)
ax.set_title("Real-Time Microphone Input")
ax.set_xlabel("Samples")
ax.set_ylabel("Amplitude")

#update func
def update(frame):
    data = np.frombuffer(stream.read(CHUNK, exception_on_overflow=False), dtype=np.int16)
    for rect, y in zip(bar_container, data):
        rect.set_height(abs(y))
    return bar_container

#animation bar
ani = FuncAnimation(fig, update, blit=False, interval=20)
plt.show()

#close / cleanup
stream.stop_stream()
stream.close()
p.terminate()
