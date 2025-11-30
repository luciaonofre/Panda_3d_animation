# CSC1034: Practical 1 - 3D Panda Animation

## Brief Description of Project:
Practical 1 is about a 3d animation of a walking panda. Through command-line arguments users can control different
aspects of the environment, including: panda and camera positions and movement, as well as toggle
between the display of one or two pandas.

It uses the animation package Panda3D and for sound effects it uses the website of free Copyright media Pixabay.

## Command Line Options
In order to use the various options this code provides for the panda and its 
environment, please use the following command lines in the terminal.

Type `python walking_panda.py` to run the program.

1. **--no_rotate** : Disable camera rotation  

`python walking_panda.py --no_rotate`

2. **--scale < value >** : Adjust the scale (size) of the panda (the default is 0.01)

To make panda smaller:
    `python walking_panda.py --scale 0.002`

To make panda bigger:
  `python walking_panda.py --scale 0.025` 

3. **--background_color < R G B A >** : Change the scene color in RGBA format (the default is 1 1 1 1)

To make it night: 
`python walking_panda.py --background_color 0.4 0.4 0.5 0.5`

4. **--camera_speed < value >** : Adjust the speed for the rotation of the camera (default 15.0)

To make the camera rotation faster: `python walking_panda.py --camera_speed 110.0` 

To make the camera rotation slower: `python walking_panda.py --camera_speed 5.0` 

5. **--actor_speed < value >** : Adjust the walking speed of the actor (default 1.0)

To make the panda walk faster: `python walking_panda.py --actor_speed 6.0`

To make the panda walk slower:`python walking_panda.py --actor_speed 0.3`

6. **--camera_position < value  >** : Adjust the camera's distance from the panda (default 20.0)

To position the camera close to the panda: `python walking_panda.py --camera_position 5.0`

To position the camera far from the panda: `python walking_panda.py --camera_position 40.0`

7. **--panda1_pos <  x y z >** : Position of the first panda

`python walking_panda.py --panda1_pos 1 10 0`

8. **--panda2_pos <  x y z >** : Position of the second panda

`python walking_panda.py --panda2_pos -1 10 0`

9. **--two_pandas** : Display two pandas, one next to each other

`python walking_panda.py --two_pandas`

Two make them walk close to each other:

`python walking_panda.py --two_pandas --panda1_pos 0.5 10 0 --panda1_pos -0.5 10 0`

To make them walk far from each other:

`python walking_panda.py --two_pandas --panda1_pos 9 10 0 --panda1_pos -9 10 0`

10. **--volume < value >** : Adjust the volume of the sound file (default 1.0)
    Note: You can choose values from 0.0 to 1.0

To have the min. volume:
`python walking_panda.py --volume 0`

To have the max. volume:
`python walking_panda.py --volume 1`

**Note:**
This package is [requirements.txt](requirements.txt)build as a part of the CSC1034: Portfolio-1.




