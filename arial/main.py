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

print("Listening to system audio....")
sample_rate = 48000
chunk_size = 24000

with loopback.recorder(
    samplerate = sample_rate,
    channels = 2
) as recorder:

    plt.ion()
    plt.figure()

    while True:
        audio = recorder.record(
            numframes = chunk_size
        )

        #Calculate RMS volume
        rms = np.sqrt(np.mean(audio**2))
        print(f"Rms volume: {rms:.5f}")

        mono = np.mean(audio, axis=1)
        fft_data = np.fft.rfft(mono)
        magnitude = np.abs(fft_data)
        print("FFT shape:", fft_data.shape)
        print("Magnitude shape:", magnitude.shape)

        groups = np.array_split(magnitude[1:], 40)
        bars = [np.mean(group) for group in groups]


        plt.clf()
        plt.bar(range(40), bars)
        plt.ylim(0, max(bars) * 1.2)
        plt.title("arial - Systems sound visual")
        plt.pause(0.01)
