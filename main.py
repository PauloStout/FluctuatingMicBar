import pyaudio
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

# --- Audio Settings ---
CHUNK = 1024           # Number of audio samples per frame
FORMAT = pyaudio.paInt16
CHANNELS = 1           # Mono audio
RATE = 44100           # Sampling rate in Hz

# --- Initialize PyAudio ---
p = pyaudio.PyAudio()
stream = p.open(format=FORMAT,
                channels=CHANNELS,
                rate=RATE,
                input=True,
                frames_per_buffer=CHUNK)

# --- Initialize Plot ---
fig, ax = plt.subplots()
x = np.arange(0, CHUNK)
bar_container = ax.bar(x, np.zeros(CHUNK), width=1.0)
ax.set_ylim(0, 5000)
ax.set_title("Real-Time Microphone Input")
ax.set_xlabel("Samples")
ax.set_ylabel("Amplitude")

# --- Update Function ---
def update(frame):
    data = np.frombuffer(stream.read(CHUNK, exception_on_overflow=False), dtype=np.int16)
    for rect, y in zip(bar_container, data):
        rect.set_height(abs(y))
    return bar_container

# --- Animate ---
ani = FuncAnimation(fig, update, blit=False, interval=20)
plt.show()

# --- Clean Up ---
stream.stop_stream()
stream.close()
p.terminate()
