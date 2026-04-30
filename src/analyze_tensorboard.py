import os
from tensorboard.backend.event_processing.event_accumulator import EventAccumulator

def analyze_logs(log_dir):
    print(f"Analyzing: {log_dir}")
    event_acc = EventAccumulator(log_dir)
    event_acc.Reload()
    
    # Show available tags
    tags = event_acc.Tags()
    print(f"Tags found: {tags.get('scalars', [])}")
    
    if 'rollout/ep_rew_mean' in event_acc.Scalars('rollout/ep_rew_mean'):
        rewards = event_acc.Scalars('rollout/ep_rew_mean')
        print(f"Latest Mean Reward: {rewards[-1].value:.2f}")
    
    if 'time/total_timesteps' in event_acc.Scalars('time/total_timesteps'):
        steps = event_acc.Scalars('time/total_timesteps')
        print(f"Total Timesteps: {steps[-1].value}")

if __name__ == "__main__":
    for ppo_dir in ["logs/PPO_1", "logs/PPO_2"]:
        if os.path.exists(ppo_dir):
            try:
                analyze_logs(ppo_dir)
            except Exception as e:
                print(f"Could not read {ppo_dir}: {e}")
