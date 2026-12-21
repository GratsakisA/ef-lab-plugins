from psychopy import prefs

# Set preferred audio libraries BEFORE importing sound
prefs.hardware['audioLib'] = ['sounddevice', 'pyo', 'PTB']

from psychopy import sound, core

# Create a 440 Hz tone that is 1 second long
my_tone = sound.Sound(
    value=440,
    secs=1.0
)

# Play the tone
my_tone.play()

# Wait for playback to finish
core.wait(1.0)