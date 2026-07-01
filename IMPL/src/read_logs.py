import os
import numpy as np
from tensorflow.python.summary.summary_iterator import summary_iterator

def analyze_logs(log_dir):
    print(f"Analyzing logs in {log_dir}...")
    for root, dirs, files in os.walk(log_dir):
        for file in files:
            if "events.out.tfevents" in file:
                path = os.path.join(root, file)
                print(f"Reading {path}")
                
                rewards = []
                lengths = []
                
                try:
                    for e in summary_iterator(path):
                        for v in e.summary.value:
                            if v.tag == "rollout/ep_rew_mean":
                                rewards.append(v.simple_value)
                            if v.tag == "rollout/ep_len_mean":
                                lengths.append(v.simple_value)
                except Exception as ex:
                    print(f"Error reading {file}: {ex}")
                
                if rewards:
                    print(f"  Final Mean Reward: {rewards[-1]}")
                if lengths:
                    print(f"  Final Mean Length: {lengths[-1]}")

if __name__ == "__main__":
    analyze_logs("logs")
