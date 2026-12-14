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


        #using matplotlib to have animated waveforms
        plt.clf()
        plt.plot(audio[:500,0])
        plt.ylim(-1, 1)
        plt.title("arial - System Sound waveform")
        plt.xlabel("Samples")
        plt.ylabel("Amplitude")
        plt.pause(0.01)
