import random
import copy


class Hat:
    def __init__(self, **kwargs):
        # Convert keyword args into list of ball colors
        self.contents = []
        for color, count in kwargs.items():
            for _ in range(count):
                self.contents.append(color)

    def draw(self, num_balls):
        # If asking more than available, return all and empty hat
        if num_balls >= len(self.contents):
            drawn = self.contents[:]
            self.contents.clear()
            return drawn

        drawn_balls = []

        for _ in range(num_balls):
            index = random.randrange(len(self.contents))
            drawn_balls.append(self.contents.pop(index))

        return drawn_balls


def experiment(hat, expected_balls, num_balls_drawn, num_experiments):
    success = 0

    for _ in range(num_experiments):
        # Create a fresh copy of the hat each time
        hat_copy = copy.deepcopy(hat)

        drawn = hat_copy.draw(num_balls_drawn)

        # Count drawn balls
        drawn_count = {}
        for ball in drawn:
            drawn_count[ball] = drawn_count.get(ball, 0) + 1

        # Check if experiment meets expectation
        passed = True
        for color, required_count in expected_balls.items():
            if drawn_count.get(color, 0) < required_count:
                passed = False
                break

        if passed:
            success += 1

    return success / num_experiments