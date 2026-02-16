import sounddevice as sd
import numpy as np

#configuration
INPUT_DEVICE_ID = 1 # input device index
OUTPUT_DEVICE_ID = 5 # output device index

#SAMPLE RATE
SAMPLE_RATE = 44100 # Sample rate in Hz

#Block size:Lower block size reduces latency but increases CPU usage
BLOCK_SIZE = 1024

def audio_callback(indata, outdata, frames, time, status):
    """
    This function is called repeatedly by the audio stream.
    indata: The audio coming FROM the mic.
    outdata: The audio going TO the speaker.
    """
    if status:
        print(status)
    # Copy input audio to output
    outdata[:] = indata

try:
    print(f"Routing audio from device {INPUT_DEVICE_ID} to device {OUTPUT_DEVICE_ID}...")
    print("Press Ctrl+C to stop.")

#Open the audio stream with the specified input and output devices
    with sd.Stream(device=(INPUT_DEVICE_ID, OUTPUT_DEVICE_ID),
                   samplerate=SAMPLE_RATE,
                   blocksize=BLOCK_SIZE,
                   dtype=np.float32,
                   latency='low',
                   channels=1, #1 for mono, 2 for stereo
                   callback=audio_callback):

        input("Audio routing is active. Press Enter to stop...")

except KeyboardInterrupt:
    print("\nAudio routing stopped by user.")
except Exception as e:
    print(f"An error occurred: {e}")
    