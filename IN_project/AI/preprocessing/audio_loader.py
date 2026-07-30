import librosa

class audio_loader():
    def __init__(self,sample_rate=22050):
        self.sample_rate= sample_rate

    def load_audio(self,path,sample_rate=22050):
        signal,sr =librosa.load(
            path=path,
            sr=sample_rate,
            mono=True   
        )   
        return signal,sr 

loader=audio_loader()
signal, sr=loader.load_audio(r"C:\Users\LENOVO\Desktop\IN_project\data\raw\emotions\Actor_01\03-01-01-01-01-01-01.wav")
print(signal,sr)
