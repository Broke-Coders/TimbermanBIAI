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

        # Actions: 0 = Left, 1 = Right
        self.action_space = spaces.Discrete(2)
        
        # Observations: [Upper_L, Upper_R, Mid_L, Mid_R, Ground_L, Ground_R, Pos]
        self.observation_space = spaces.Box(low=0, high=1, shape=(4,), dtype=np.float32)

    def step(self, action):
        # 1. Execute action
        if action == 0:
            self.controller.move_left()
        else:
            self.controller.move_right()

        # Reduced delay from 0.1 to 0.04 to allow higher speed at 160+ scores
        import time
        time.sleep(0.04)

        # 2. Get new observation
        obs = self.vision.get_observation()

        # 3. Check for game over state
        terminated = self.vision.is_game_over()
        
        # 4. Calculate reward
        # Positive reward for survival, significant penalty for losing
        reward = 1.0 if not terminated else -100.0
        
        truncated = False
        info = {}

        return obs, reward, terminated, truncated, info

    def reset(self, seed=None, options=None):
        """Resets the environment by triggering a game restart."""
        super().reset(seed=seed)
        self.controller.restart_game()
        obs = self.vision.get_observation()
        return obs, {}
