import soundcard as sc
import numpy as np
import matplotlib.pyplot as plt
import time

#get default output device
speaker  = sc.default_speaker()
print("Output device:", speaker.name)

#Get loopback interface
loopback = sc.get_microphone(
    id = speaker.name,
    include_loopback = True
)

sample_rate = 48000
chunk_size = 1024
buffer_size = 4096
number_of_bars = 40

audio_buffer = np.zeros(buffer_size)
window = np.hanning(buffer_size)
smooth_bars = np.zeros(number_of_bars)

plt.ion()
fig, ax = plt.subplots()
bar_positions = np.arange(-20, 20)

bar_container = ax.bar(
    range(number_of_bars),
    np.zeros(number_of_bars),
    width=0.85
)

ax.set_ylim(0, 1.1)
ax.set_xlim(-1, number_of_bars)
ax.set_title("arial - Systems sound visualiser")


print("arial is Lisntening")
with loopback.recorder(
    samplerate = sample_rate,
    channels = 2
) as recorder:

    while True:
        audio = recorder.record(
            numframes = chunk_size
        )

        mono = np.mean(audio, axis=1)

        audio_buffer[:-chunk_size] = audio_buffer[chunk_size:]
        audio_buffer[-chunk_size:] = mono
        windowed_audio = audio_buffer * window
        fft_data = np.fft.rfft(windowed_audio)

        magnitude = (2 * np.abs(fft_data) / np.sum(window))
        groups  = np.array_split(magnitude[1:], number_of_bars)

        bars = np.array([np.mean(group) for group in groups])

        #Calculate RMS volume
        rms = np.sqrt(np.mean(audio**2))
        print(f"Rms volume: {rms:.5f}")

        target_bars = np.array(bars)
        speed = np.where(
            target_bars > smooth_bars,
            0.25,
            0.08
        )
        smooth_bars += (target_bars - smooth_bars) * speed

        for bar, height in zip(bar_container, smooth_bars):
            bar.set_height(height)
        fig.canvas.draw_idle()
        plt.pause(0.01)
