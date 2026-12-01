from matplotlib import pyplot as plt
import random

class Arm():
    def __init__(self, rand: random.Random):
        self.k = 0
        self.value = 0
        self.rand = rand
        self.mean = self.rand.gauss()
    
    def pull(self, constant):
        self.k += 1
        reward = self.rand.gauss(self.mean)
        if constant:
            self.value += 0.05 * (reward - self.value)
        else:
            self.value += 1.0 / self.k * (reward - self.value)
        return reward
    
class Run():
    def __init__(self, rand: random.Random, epsilon: float):
        self.arms = [Arm(rand) for _ in range(10)]
        self.rand = rand
        self.epsilon = epsilon
    def step(self, constant=False):
        max_mean = max(self.arms, key=lambda a: a.mean).mean
        if self.rand.random() < self.epsilon:
            arm = self.rand.choice(self.arms)
        else:
            arm = max(self.arms, key=lambda a: a.value)
        optimal = arm.mean == max_mean
        reward = arm.pull(constant)

        for a in self.arms:
            a.mean += self.rand.gauss(0.0, 0.05)
        
        return optimal, reward

def study(constant=False):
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
                o, a = run.step(constant)
                avg += a
                optimal += o
            avg /= run_count
            optimal /= run_count
            avg_reward[i].append(avg)
            optimal_action[i].append(optimal)

    plt.plot(avg_reward[0], label='ε = 0')
    plt.plot(avg_reward[1], label='ε = 0.1')
    plt.plot(avg_reward[2], label='ε = 0.01')
    plt.legend()
    if constant: 
        plt.title('Average Reward (Constant step)')
        plt.savefig("average_reward_c_step.png", dpi=300, bbox_inches="tight")
    else:
        plt.title('Average Reward (Non constant step)')
        plt.savefig("average_reward_nc_step.png", dpi=300, bbox_inches="tight")

    plt.clf()

    plt.plot(optimal_action[0], label='ε = 0')
    plt.plot(optimal_action[1], label='ε = 0.1')
    plt.plot(optimal_action[2], label='ε = 0.01')
    plt.legend()
    if constant: 
        plt.title('Optimal Action (Constant step)')
        plt.savefig("optimal_action_c_step.png", dpi=300, bbox_inches="tight")
    else:
        plt.title('Optimal Action (Non constant step)')
        plt.savefig("optimal_action_nc_step.png", dpi=300, bbox_inches="tight")
    plt.clf()
    
    

if __name__ == '__main__':
    study(True)
    study(False)