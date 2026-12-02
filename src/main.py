# ---------------------------------------------------------------------------- #
#                                                                              #
# 	Module:       main.py                                                      #
# 	Author:       student                                                      #
# 	Created:      11/13/2026, 2:58:06 PM                                       #
# 	Description:  V5 project                                                   #
#                                                                              #
# ---------------------------------------------------------------------------- #

# Library imports
from vex import *

brain = Brain()
controller = Controller()

# I put all these in an object so it's more organized
class Wahmbulance:
    def __init__(self):

        # Initialize all wheels
        self.front_left = Motor(Ports.PORT9, True) # The True arg reverses the motor direction, which has to be done since the motor was screwed into the robot reversed, so this undoes it
        self.front_right = Motor(Ports.PORT2)
        self.back_left = Motor(Ports.PORT10, True)
        self.back_right = Motor(Ports.PORT1)

        # Motors in charge of turning
        self.left_motors = MotorGroup(self.front_left, self.back_left)
        self.right_motors = MotorGroup(self.front_right, self.back_right)

        self.drivetrain = DriveTrain(self.left_motors, self.right_motors) # Group of motors in charge of driving

        # Motors in charge of the stretcher
        self.stretch_motor_1 = Motor(Ports.PORT11)
        self.stretch_motor_2 = Motor(Ports.PORT20, True)
        self.stretch_motors = MotorGroup(self.stretch_motor_1, self.stretch_motor_2)

        # Set the max torque for all motors to 40% to avoid overheating due to friction
        self.left_motors.set_max_torque(40, PERCENT)
        self.right_motors.set_max_torque(40, PERCENT)
        self.stretch_motors.set_max_torque(100, PERCENT)

        self.stretch_motors.set_stopping(HOLD) # Make the motors hold when stopped instead of disengaging

    def drive(self, tilt_degree):

        # Drive FORWARD
        # Velocity is y = 1.5x, where y is the RPM and x is the tilt of the joystick
        # If the value is negative, the drivetrain automatically reverses
        self.drivetrain.drive(FORWARD, tilt_degree * 1.5, RPM)

    def turn(self, tilt_degree):
        self.drivetrain.turn(RIGHT, tilt_degree * 1.5, RPM)

    def stretch(self, button=0): # button = 1 is UP, button = 2 is DOWN
        if button == 1: self.stretch_motors.spin(FORWARD, 100)
        elif button == 2:
            self.stretch_motors.set_stopping(COAST) # Make it so that the motors disengage when stopped so gravity can act
            self.stretch_motors.stop()
        else:
            self.stretch_motors.set_stopping(HOLD)
            self.stretch_motors.stop()

    def stop(self): self.drivetrain.stop()

wahmbulance = Wahmbulance()

def autonomous():
    pass

def user_control():
    while True: # While true to consistently check the changing values on the robot (joystick position, etc.)
        
        if controller.buttonUp.pressing(): wahmbulance.stretch(button=1)
        elif controller.buttonLeft.pressing(): wahmbulance.stretch(button=2)


comp = Competition(user_control, autonomous) # Put both function in a Competition object so they can be called by the external VEX device