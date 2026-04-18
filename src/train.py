from stable_baselines3 import PPO
from env_wrapper import TimbermanEnv

# Definicja regionu okna gry (trzeba dostosować po ekran)
GAME_REGION = {"top": 100, "left": 100, "width": 600, "height": 800}

def train():
    env = TimbermanEnv(game_region=GAME_REGION)

    # MlpPolicy dla wektora cech
    model = PPO("MlpPolicy", env, verbose=1, tensorboard_log="./logs/")

    print("Rozpoczynanie treningu...")
    model.learn(total_timesteps=100000)
    
    model.save("models/timberman_ppo_v1")
    print("Trening zakończony, model zapisany.")

if __name__ == "__main__":
    train()
