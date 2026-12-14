import soundcard as sc
import numpy as np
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
    while True:
        audio = recorder.record(
            numframes = chunk_size
        )

        print("shape:", audio.shape)
        print("1st 10 samples:", audio[:10])

        #Calculate RMS volume
        rms = np.sqrt(np.mean(audio**2))
        print(f"Rms volume: {rms:.5f}")

        time.sleep(0.01)
