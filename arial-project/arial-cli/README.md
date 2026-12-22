# arial

An audio visualiser for your terminal. It listens to your system audio and draws smooth, reactive bars.

## Install

    pip install arial-cli

## Run

    arial

Press Ctrl+C to quit.


## macOS setup

macOS doesn't let apps record system audio directly, so arial uses the free
BlackHole virtual audio device. This is a one-time setup.

1. Install BlackHole. If you have Homebrew, run this (arial can also offer to
   run it for you the first time you start it):

       brew install blackhole-2ch

   If it doesn't show up, restart your Mac.

2. Open Audio MIDI Setup (search for it in Spotlight). Click the + button at
   the bottom left and choose Create Multi-Output Device. Tick your speakers or
   headphones first, then BlackHole 2ch.

3. Right-click the Multi-Output Device and choose "Use This Device For Sound
   Output". You will still hear your music.

4. Allow your terminal to use the microphone: System Settings > Privacy &
   Security > Microphone.

Then run `arial`.

Note: macOS can't change the volume of a Multi-Output Device, so adjust the
volume in the app you are playing music from.

Windows and Linux need no extra setup.
