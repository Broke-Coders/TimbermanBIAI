import pygetwindow as gw
from stable_baselines3 import PPO
from env_wrapper import TimbermanEnv
from stable_baselines3.common.callbacks import CheckpointCallback
import os

def train():
    # Get the directory where the script is located
    script_dir = os.path.dirname(os.path.abspath(__file__))
    project_root = os.path.dirname(script_dir)
    
    logs_dir = os.path.join(project_root, "logs")
    models_dir = os.path.join(project_root, "models")

    # Save a checkpoint every 50,000 steps
    checkpoint_callback = CheckpointCallback(
        save_freq=50000,
        save_path=models_dir,
        name_prefix="timberman_ppo_checkpoint"
    )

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
            learning_rate=0.0003,
            n_steps=2048,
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
