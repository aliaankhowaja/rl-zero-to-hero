from matplotlib import pyplot as plt
import random

class Arm():
    def __init__(self, rand: random.Random):
        self.k = 0
        self.value = 0
        self.rand = rand
        self.mean = self.rand.gauss()
    
    def pull(self):
        self.k += 1
        reward = self.rand.gauss(self.mean)
        self.value += 1.0 / self.k * (reward - self.value)
        return reward
    
class Run():
    def __init__(self, rand: random.Random, epsilon: float):
        self.arms = [Arm(rand) for _ in range(10)]
        self.rand = rand
        self.epsilon = epsilon
    def step(self):
        if self.rand.random() < self.epsilon:
            return self.rand.choice(self.arms).pull()
        else:
            return max(self.arms, key=lambda a: a.value).pull()

def main():
    avg_reward = []
    epsilon = 0.1
    rand = random.Random(42)
    steps = 1000
    run_count = 1000
    for i, epsilon in enumerate([0, 0.01, 0.1]):
        avg_reward.append([])
        runs = [Run(rand, epsilon) for _ in range(run_count)]
        for step in range(steps):
            avg = 0.0
            for run in runs:
                avg += run.step()
            avg /= run_count
            avg_reward[i].append(avg)

    plt.plot(avg_reward[0], label='ε = 0')
    plt.plot(avg_reward[1], label='ε = 0.1')
    plt.plot(avg_reward[2], label='ε = 0.01')
    plt.legend()
    plt.savefig("bandit.png", dpi=300, bbox_inches="tight")

if __name__ == '__main__':
    main()