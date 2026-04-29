import pygetwindow as gw
from stable_baselines3 import PPO
from env_wrapper import TimbermanEnv
import os

def train():
    # 1. Dynamically find the game window
    title = "Timberman"
    windows = [w for w in gw.getWindowsWithTitle(title) if w.title == title]
    
    if not windows:
        print(f"ERROR: Could not find window '{title}'. Please make sure the game is running.")
        return
    
    win = windows[0]
    print(f"Found game window: {win.title} at ({win.left}, {win.top})")
    
    # Define region for the environment
    game_region = {"top": win.top, "left": win.left, "width": win.width, "height": win.height}

    # 2. Initialize Environment
    env = TimbermanEnv(game_region=game_region)

    # 3. Configure PPO Agent
    # We use MlpPolicy because our observation is a simple feature vector (3 values)
    model = PPO(
        "MlpPolicy", 
        env, 
        verbose=1, 
        learning_rate=0.0003,
        n_steps=2048,
        batch_size=64,
        n_epochs=10,
        tensorboard_log="./logs/"
    )

    # 4. Start Learning
    print("Starting training... Switch to the game window now!")
    # We'll start with a smaller number of steps to verify everything works
    try:
        model.learn(total_timesteps=50000)
        
        # 5. Save Model
        if not os.path.exists("models"):
            os.makedirs("models")
        model.save("models/timberman_ppo_v1")
        print("Training complete. Model saved to models/timberman_ppo_v1")
    except KeyboardInterrupt:
        print("Training interrupted. Saving current progress...")
        model.save("models/timberman_ppo_interrupted")

if __name__ == "__main__":
    train()
