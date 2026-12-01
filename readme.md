# RL zero to hero

## Day 1: Stationary bandits

Compare greedy action selection (ε = 0) with ε-greedy exploration (ε = 0.01 and 0.1).

| Experiment | Average reward | Optimal action selection |
| --- | --- | --- |
| [Stationary bandits](bandits/stationary_env/bandits.py) | ![Stationary bandits average reward](bandits/stationary_env/average_reward.png) | ![Stationary bandits optimal action selection](bandits/stationary_env/optimal_action.png) |

## Day 2: Non-stationary bandits and UCB

Compare two update rules for drifting rewards, then explore upper confidence bound (UCB) action selection alongside ε-greedy.

| Experiment | Average reward | Optimal action selection |
| --- | --- | --- |
| [Non-stationary, non-constant step size](bandits/non_stationary_env/bandits.py) | ![Non-stationary, non-constant step size average reward](bandits/non_stationary_env/average_reward_nc_step.png) | ![Non-stationary, non-constant step size optimal action selection](bandits/non_stationary_env/optimal_action_nc_step.png) |
| [Non-stationary, constant step size](bandits/non_stationary_env/bandits.py) | ![Non-stationary, constant step size average reward](bandits/non_stationary_env/average_reward_c_step.png) | ![Non-stationary, constant step size optimal action selection](bandits/non_stationary_env/optimal_action_c_step.png) |
| [UCB and ε-greedy](bandits/ucb/bandits.py) | ![UCB and ε-greedy average reward](bandits/ucb/average_reward.png) | ![UCB and ε-greedy optimal action selection](bandits/ucb/optimal_action.png) |
