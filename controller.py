class Controller:

    PROCESS_VALUE_COMPUTE_MIN_VALUE = -25
    PROCESS_VALUE_COMPUTE_MAX_VALUE = 25

    def __init__(self, setpoint, kp):
        self.setpoint = setpoint
        self.kp = kp
        self.output = 0
        self.process_value = 0

    def compute(self, process_value, current_manipulated_variable):
        self.process_value = process_value

        if ((self.process_value < self.PROCESS_VALUE_COMPUTE_MIN_VALUE) or (self.process_value > self.PROCESS_VALUE_COMPUTE_MAX_VALUE)):
            error = self.setpoint - self.process_value
            manipulated_variable = self.kp * error
            current_manipulated_variable -= manipulated_variable
            self.output = current_manipulated_variable
        else:
            self.output = current_manipulated_variable
        
        return self.output
