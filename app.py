import sounddevice as sd
import numpy as np
import customtkinter as ctk

# Configuration
ctk.set_appearance_mode("dark")  
ctk.set_default_color_theme("blue")  

class AudioRouterApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("Audio Router")
        self.geometry("400x300")

        self.stream = None
        self.is_running = False
        self.volume = 1.0

        #UI layout

        #title
        self.title_label = ctk.CTkLabel(self, text="Audio Router", font=ctk.CTkFont(size=24, weight="bold"))
        self.title_label.pack(pady=20)

        #input device selection
        self.input_label = ctk.CTkLabel(self, text="Select Input Microphone:")
        self.input_label.pack(pady=(10, 0))
        self.input_dropdown = ctk.CTkOptionMenu(self, values=self.get_device_names(kind="input"))
        self.input_dropdown.pack(pady=5)

        #output device selection
        self.output_label = ctk.CTkLabel(self, text="Select Output device:")
        self.output_label.pack(pady=(10, 0))
        self.output_dropdown = ctk.CTkOptionMenu(self, values=self.get_device_names(kind="output"))
        self.output_dropdown.pack(pady=5)

        #Volume control
        self.volume_label = ctk.CTkLabel(self, text="Volume:")
        self.volume_label.pack(pady=(15, 0))
        self.volume_slider = ctk.CTkSlider(self, from_=0.0, to=3.0, command=self.update_volume)
        self.volume_slider.set(1.0)
        self.volume_slider.pack(pady=5)

        #Start/Stop button
        self.action_button = ctk.CTkButton(self, text="Start Stream", command=self.toggle_stream, fg_color="white", hover_color="blue")
        self.action_button.pack(pady=30)

        #Status label
        self.status_label = ctk.CTkLabel(self, text="Status: Ready", text_color="gray")
        self.status_label.pack(pady=5)

    def get_device_names(self, kind="input"):
        devices = sd.query_devices()
        device_names = []
        for i, device in enumerate(devices):
            if kind == "input" and device['max_input_channels'] > 0:
                device_names.append(f"{i}: {device['name']}")
            elif kind == "output" and device['max_output_channels'] > 0:
                device_names.append(f"{i}: {device['name']}")
        return device_names
    
    def update_volume(self, value):
        self.volume = float(value)
        self.volume_label.configure(text=f"Volume: {self.volume:.1f}x")

    def audio_callback(self, indata, outdata, frames, time, status):
        #audio processing loop
        if status:
            print(status)
        outdata[:] = indata * self.volume
    
    def toggle_stream(self):
        if not self.is_running:
            #START STREAM
            try:
                in_id = int(self.input_dropdown.get().split(":")[0])
                out_id = int(self.output_dropdown.get().split(":")[0])

                self.stream = sd.Stream(device=(in_id, out_id), samplerate=44100, blocksize=1024, dtype=np.float32, latency='low', channels=1, callback=self.audio_callback)

                self.stream.start()
                self.is_running = True
                self.status_label.configure(text="Status: Streaming", text_color="green")
                self.action_button.configure(text="Stop Stream", fg_color="red", hover_color="darkred")
            except Exception as e:
                self.status_label.configure(text=f"Error: {e}", text_color="red")
        else:
            #STOP STREAM logic
            if self.stream:
                self.stream.stop()
                self.stream.close()
                self.stream = None
            self.is_running = False
            self.status_label.configure(text="Status: Stopped", text_color="gray")
            self.action_button.configure(text="Start Stream", fg_color="white", hover_color="blue")
    
if __name__ == "__main__":
    app = AudioRouterApp()
    app.mainloop()
