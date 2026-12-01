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
        max_mean = max(self.arms, key=lambda a: a.mean).mean
        if self.rand.random() < self.epsilon:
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
    for i, epsilon in enumerate([0, 0.1, 0.01]):
        avg_reward.append([])
        optimal_action.append([])

        runs = [Run(rand, epsilon) for _ in range(run_count)]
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

    plt.plot(avg_reward[0], label='ε = 0')
    plt.plot(avg_reward[1], label='ε = 0.1')
    plt.plot(avg_reward[2], label='ε = 0.01')
    plt.title('Average Reward')
    plt.legend()
    plt.savefig("average_reward.png", dpi=300, bbox_inches="tight")

    plt.clf()

    plt.plot(optimal_action[0], label='ε = 0')
    plt.plot(optimal_action[1], label='ε = 0.1')
    plt.plot(optimal_action[2], label='ε = 0.01')
    plt.title('Optimal Action')
    plt.legend()
    plt.savefig("optimal_action.png", dpi=300, bbox_inches="tight")

if __name__ == '__main__':
    main()