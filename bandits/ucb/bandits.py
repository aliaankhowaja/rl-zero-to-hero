from matplotlib import pyplot as plt
import random
from math import sqrt, log
class Arm():
    def __init__(self, rand: random.Random):
        self.k = 1
        self.value = 0
        self.rand = rand
        self.mean = self.rand.gauss()
    
    def pull(self):
        self.k += 1
        reward = self.rand.gauss(self.mean)
        self.value += 1.0 / self.k * (reward - self.value)
        return reward


class Run():
    def __init__(self, rand: random.Random, epsilon: float, ucb=True, c=2):
        self.arms = [Arm(rand) for _ in range(10)]
        self.rand = rand
        self.epsilon = epsilon
        self.t = 0
        self.ucb = ucb
        self.c = c
    def step(self):
        self.t += 1
        max_mean = max(self.arms, key=lambda a: a.mean).mean
        if self.rand.random() < self.epsilon:
            if self.ucb:
                arm = max(self.arms, key=lambda a: a.value + self.c * sqrt(log(self.t)/a.k))
            else:
                arm = self.rand.choice(self.arms)
        else:
            arm = max(self.arms, key=lambda a: a.value)
        optimal = arm.mean == max_mean
        return optimal, arm.pull()

def main():
    avg_reward, optimal_action = [], []
    epsilon = 0.1
    rand = random.Random(42)
    steps = 1000
    run_count = 2000
    for i, ucb in enumerate([True, False]):
        avg_reward.append([])
        optimal_action.append([])

        runs = [Run(rand, epsilon, ucb, 2) for _ in range(run_count)]
        for step in range(steps):
            avg = 0.0
            optimal = 0.0
            for run in runs:
                o, a = run.step()
                avg += a
                optimal += o
            avg /= run_count
            optimal /= run_count
            avg_reward[i].append(avg)
            optimal_action[i].append(optimal)

    plt.plot(avg_reward[0], label='c = 2')
    plt.plot(avg_reward[1], label='ε = 0.1')
    plt.title('Average Reward')
    plt.legend()
    plt.savefig("average_reward.png", dpi=300, bbox_inches="tight")

    plt.clf()

    plt.plot(optimal_action[0], label='c = 2')
    plt.plot(optimal_action[1], label='ε = 0.1')
    plt.title('Optimal Action')
    plt.legend()
    plt.savefig("optimal_action.png", dpi=300, bbox_inches="tight")

if __name__ == '__main__':
    main()