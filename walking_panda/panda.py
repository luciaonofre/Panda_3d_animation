from math import pi, sin, cos
from direct.showbase.ShowBase import ShowBase
from panda3d.core import Point3
from direct.task import Task
from direct.actor.Actor import Actor
import argparse

class WalkingPanda(ShowBase):
    def __init__(self, no_rotate=False, scale=0.001, background_color=(1, 1, 1, 1),
                 camera_speed=15.0, actor_speed=6.0, camera_position=20.0,
                 panda1_pos=(0, 10, 0), panda2_pos=(-3, 10, 0), two_pandas=False,
                 sound_file="jungle-sounds.mp3", volume=1.0):

        ShowBase.__init__(self)
        self.no_rotate = no_rotate
        self.camera_speed = camera_speed
        self.actor_speed = actor_speed
        self.camera_position = camera_position

        # Load the environment model
        self.scene = self.loader.loadModel("models/environment")
        self.scene.reparentTo(self.render)
        self.scene.setScale(0.25, 0.25, 0.25)
        self.scene.setPos(-8, 42, 0)
        self.scene.setColor(*background_color)

        # Add the spinCameraTask procedure to the task manager
        self.taskMgr.add(self.spinCameraTask, "SpinCameraTask")

        # Load and transform the first panda actor
        self.panda1 = Actor("models/panda-model", {"walk": "models/panda-walk4"})
        self.panda1.reparentTo(self.render)
        self.panda1.setScale(scale, scale, scale)
        self.panda1.setPos(*panda1_pos)  # Use parsed position for panda1
        self.panda1.loop("walk")
        self.panda1.setPlayRate(actor_speed, "walk")

        # Optionally load the second panda actor based on the --two_pandas command
        if two_pandas:
            self.panda2 = Actor("models/panda-model", {"walk": "models/panda-walk4"})
            self.panda2.reparentTo(self.render)
            self.panda2.setScale(scale, scale, scale)
            self.panda2.setPos(*panda2_pos)  # Use parsed position for panda2
            self.panda2.loop("walk")
            self.panda2.setPlayRate(actor_speed, "walk")

        # Load and add sound effect for the panda
        mySound = self.loader.loadSfx(sound_file)
        mySound.setLoop(True)
        mySound.setVolume(volume)
        mySound.play()

    # Adjust camera rotation for the actor
    def spinCameraTask(self, task):
        if not self.no_rotate:
            angleDegrees = task.time * self.camera_speed
            angleRadians = angleDegrees * (pi / 180.0)
            self.camera.setPos(
                self.camera_position * sin(angleRadians),
                -self.camera_position * cos(angleRadians),
                7
            )
            self.camera.lookAt(Point3(0, 7, 4))
        else:
            self.camera.setPos(self.camera_position, 0, 7)
            self.camera.lookAt(Point3(0, 7, 4))

        return Task.cont

