class Plan:

    def __init__(self):

        self.steps = []

    def add_step(self, step):

        self.steps.append(step)

    def get_steps(self):

        return self.steps
    def update_step_result(self, step_number, result):

        for step in self.steps:

            if step["step"] == step_number:
                step["result"] = result
                return