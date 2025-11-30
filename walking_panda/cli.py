from . import panda

import argparse

def cli():
    parser = argparse.ArgumentParser(prog="walking_panda")
    parser.add_argument("--no_rotate", help="Suppress Rotation",
                        action="store_true")
    parser.add_argument("--scale", type=float, default=0.01, help="Set the scale of the Panda (default: 0.001)")
    parser.add_argument("--background_color", type=float, nargs=4, default=[1, 1, 1, 1],
                        metavar=('R', 'G', 'B', 'A'), help="Set the scene color in RGBA format (default: 1 1 1 1)")
    parser.add_argument("--camera_speed", type=float, default=15.0,
                        help="Adjust the camera rotation speed (default: 6.0)")
    parser.add_argument("--actor_speed", type=float, default=1.0,
                        help="Adjust the walking speed of the actor (default: 1.0)")
    parser.add_argument("--camera_position", type=float, default=20.0,
                        help="Set the camera's distance from the Panda (default: 20.0)")
    parser.add_argument("--panda1_pos", type=float, nargs=3, default=[-5, 10, 0],
                        help="Position of the first panda as three floats (x, y, z).")
    parser.add_argument("--panda2_pos", type=float, nargs=3, default=[5, 10, 0],
                        help="Position of the second panda as three floats (x, y, z).")
    parser.add_argument("--two_pandas", action="store_true", help="Display two pandas instead of one.")
    parser.add_argument("--sound_file", type=str, default="jungle-sounds.mp3",
                        help="The sound file that is to be played: (default: 'jungle-sounds.mp3').")
    parser.add_argument("--volume", type=float, default=1.0,
                        help="Adjust the sound volume (0.0 to 1.0, default: 1.0).")
    args = parser.parse_args()

    walking = panda.WalkingPanda(**vars(args))
    walking.run()