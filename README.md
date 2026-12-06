# Phygital Wellness

Seven calm, playful activities that use a phone’s sensors, for anyone from children to grandparents. Free, offline, no accounts,
and nothing leaves the phone. Built with ImpactShala’s mission in mind: children’s learning, wellbeing and belonging.

| Activity | What you do | Sensor | On a computer |
| --- | --- | --- | --- |
| **Breathing Banyan** | Breathe with a tree that grows and settles: in for 4, hold for 2, out for 6. Or blow gently to send its seeds flying, or lie down with the phone on your tummy. | Microphone (blowing), motion (tummy) | Breathing with the tree, and blowing (laptop microphones work) |
| **Steps for the Goals** | Every 500 steps unlocks a fact about the UN Global Goals on education (4), health and well-being (3) and partnerships (17). A class can add the steps of a walk together. | Step counting | “Add a class walk” |
| **Exaggerades** | Charades with the phone on your forehead: act out a **feeling**, or **something people do together**, and over-act it. Tilt down when guessed, up to pass. A discussion prompt follows each round. | Tilt; camera optional (live only, never saved) | Arrow keys or tap the screen |
| **Tilt and Count** | Tilt to roll a ball into the right answer: adding to 10, adding and taking away to 20, or times tables. | Tilt | Arrow keys, or drag the ball |
| **Kindness Dice** | Shake to roll the day’s kindness challenge, then count each kind act done. | Shake | Tap the dice |
| **Quiet Critters** | Keep the room quiet so a sleeping animal stays asleep. Choose from 16 animals (light sleepers wake more easily), count down from a set time or count up to the quietest stretch, and set the loudness threshold. Each animal has a fact about its hearing or sleep. | Microphone, as a sound level meter (approximate; phones aren’t calibrated) | The same, with a laptop microphone |
| **Bubble Wand** | Wave to blow bubbles, like a real wand: **wave slowly** for one giant bubble that floats off when you stop, **side to side** for a ribbon of bubbles, **up and down** for big wobbly ones, **in a circle** for a swirl (warm colours clockwise, cool anticlockwise), and **shake** for foam. Tap a bubble to pop it. The gesture is recognised from about a second of movement: its strength, direction, back-and-forth rhythm and turning. Grew from *Bubble Wand*, a 2020 Classroom of the Future concept. | Motion sensors | Wave the mouse, or use the arrow keys, across the bubbles |

## Privacy and safeguarding
- Nothing is sent anywhere: no analytics, accounts or uploads. Progress (steps, breaths, kind acts) is kept in the browser on that phone.
- The microphone and camera work only during an activity, are never recorded, and stop when you leave it.
- **In schools, never film children without the school’s permission**, even though the camera view in Exaggerades is not saved.

## Accuracy
The Global Goals facts are paraphrased from the official targets of SDGs 3, 4 and 17 (UN, 2015). The breathing pattern (a longer breath
out than in) is a common relaxation technique; the app is not a medical device.

## Publishing on aibenar.dev
Create a repository named `Phygital-Wellness`, add these files (including the hidden `.nojekyll`), and turn on GitHub Pages. It will
appear at https://aibenar.dev/Phygital-Wellness/. Sensors and the microphone need HTTPS, which GitHub Pages provides.

## Name
Before investing in the name, search the UK IPO and WIPO trade mark registers. “Phygital” is a common marketing word, so a name built
from two everyday words may be hard to register.


## Tests
`pip install pytest playwright && python -m playwright install chromium && pytest -q tests`: Bubble Wand's gestures (fed in as motion-sensor readings at 60 a second), both swirl directions, the giant bubble, finger waving, popping, fitting a phone screen, and accessibility in light and dark.

## Licence
This project is licensed under the MIT licence — see `LICENSE`. The Global Goals facts are paraphrased from the official UN targets, as noted under Accuracy above.
