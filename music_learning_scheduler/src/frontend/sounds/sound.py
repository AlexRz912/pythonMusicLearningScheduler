from time import sleep
import winsound

class Sound:
    def play_metronome(self, bpm, metronome_ticks):
        count = 0
        while count <= metronome_ticks:
            if stop == True:
                return
            sleep(self._set_metronome_pace(bpm))
            self._play_beat_sound()
            count += 1

    def _play_beat_sound(self):
        winsound.PlaySound("beat.wav", winsound.SND_FILENAME | winsound.SND_ASYNC)

    def _set_metronome_pace(self, bpm):
        return 60 / bpm # 60 seconds

