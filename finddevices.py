import sounddevice as sd 
def list_devices():
    print("Available audio devices:\n")

    print(sd.query_devices())

if __name__ == "__main__":
    list_devices()