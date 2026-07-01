import pygetwindow as gw
from stable_baselines3 import PPO
from stable_baselines3.common.vec_env import DummyVecEnv, VecFrameStack # NOWE IMPORTY
from env_wrapper import TimbermanEnv
from stable_baselines3.common.monitor import Monitor
from stable_baselines3.common.callbacks import CheckpointCallback
import os

from datetime import datetime

def train():
    # Get the directory where the script is located
    script_dir = os.path.dirname(os.path.abspath(__file__))
    project_root = os.path.dirname(os.path.dirname(script_dir))
    
    logs_dir = os.path.join(project_root, "DATA", "logs")
    models_dir = os.path.join(project_root, "DATA", "models")
    
    # Ensure directories exist
    os.makedirs(models_dir, exist_ok=True)
    os.makedirs(logs_dir, exist_ok=True)

    # Save a checkpoint every 5,000 steps (much more frequent!)
    checkpoint_callback = CheckpointCallback(
        save_freq=5000,
        save_path=models_dir,
        name_prefix="ppo_checkpoint"
    )

    # ... (rest of window detection and env setup remains the same) ...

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
    base_env = TimbermanEnv(game_region=game_region)

    vec_env = DummyVecEnv([lambda: Monitor(base_env)])
    env = VecFrameStack(vec_env, n_stack=4)

    # 3. Configure PPO Agent (Load existing or create new)
    # Look for the latest checkpoint or interrupted model
    existing_models = [f for f in os.listdir(models_dir) if f.endswith(".zip")]
    model_path = None
    
    if existing_models:
        # Sort by modification time to get the latest
        existing_models.sort(key=lambda x: os.path.getmtime(os.path.join(models_dir, x)), reverse=True)
        model_path = os.path.join(models_dir, existing_models[0])
        print(f"Found existing model: {model_path}. Resuming training...")
        model = PPO.load(model_path, env=env, tensorboard_log=logs_dir)
    else:
        print("No existing model found. Starting training from scratch...")
        model = PPO(
            "MlpPolicy", 
            env, 
            verbose=1, 
            learning_rate=0.0005,
            n_steps=512,
            ent_coef=0.01,
            gamma=0.98,
            policy_kwargs=dict(net_arch=[32, 32]),
            batch_size=64,
            n_epochs=10,
            tensorboard_log=logs_dir
        )

    # 4. Start Learning
    print(f"Starting training... Logs will be saved to: {logs_dir}")
    try:
        # Increased to 1,000,000 for overnight run
        model.learn(total_timesteps=1000000, callback=checkpoint_callback)
        
        # 5. Save Final Model
        if not os.path.exists(models_dir):
            os.makedirs(models_dir)
        save_path = os.path.join(models_dir, "timberman_ppo_final")
        model.save(save_path)
        print(f"Training complete. Model saved to: {save_path}")
    except KeyboardInterrupt:
        print("Training interrupted. Saving current progress...")
        if not os.path.exists(models_dir):
            os.makedirs(models_dir)
        save_path = os.path.join(models_dir, "timberman_ppo_interrupted")
        model.save(save_path)

if __name__ == "__main__":
    train()
