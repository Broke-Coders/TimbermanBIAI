import gymnasium as gym
from gymnasium import spaces
import numpy as np
from vision import TimbermanVision
from controller import TimbermanController

class TimbermanEnv(gym.Env):
    def __init__(self, game_region):
        super(TimbermanEnv, self).__init__()
        self.vision = TimbermanVision(region=game_region)
        self.controller = TimbermanController()

        # Akcje: 0 = Lewo, 1 = Prawo
        self.action_space = spaces.Discrete(2)
        
        # Obserwacje: Wektor cech z wizji (np. 3 wartości)
        self.observation_space = spaces.Box(low=0, high=1, shape=(3,), dtype=np.float32)

    def step(self, action):
        # 1. Wykonanie akcji
        if action == 0:
            self.controller.move_left()
        else:
            self.controller.move_right()

        # 2. Pobranie nowego stanu
        obs = self.vision.get_observation()

        # 3. Obliczenie nagrody i sprawdzenie końca gry
        # TODO: Implementacja logiki nagród i detekcji końca gry
        reward = 1.0
        terminated = False 
        truncated = False
        info = {}

        return obs, reward, terminated, truncated, info

    def reset(self, seed=None, options=None):
        super().reset(seed=seed)
        self.controller.restart_game()
        obs = self.vision.get_observation()
        return obs, {}
