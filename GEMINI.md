# Timberman AI - Project Overview

This project focuses on developing an autonomous AI agent capable of playing the arcade game "Timberman" from scratch. The agent relies exclusively on visual perception, processed through Convolutional Neural Networks (CNNs) and trained using Deep Reinforcement Learning (DRL).

## Technical Stack

- **Core Language:** Python 3.x
- **Computer Vision:** OpenCV (image processing, template matching), MSS (high-speed screen capture)
- **Reinforcement Learning:** Stable-Baselines3 (PPO algorithm), PyTorch (deep learning backend)
- **Environment:** Gymnasium (custom environment wrapper)
- **System Interaction:** `ctypes` (keyboard event simulation), `pygame-ce` (testing, rendering, and debugging)

## System Architecture

The project is structured into several interconnected modules:

1.  **Perception Module:** Responsible for real-time screen capturing of the Timberman game window.
2.  **Preprocessing Module:** Converts raw RGB frames into optimized grayscale matrices (downscaling and normalization) to reduce computational load.
3.  **Environment Module:** A custom wrapper built on the Gymnasium API that calculates rewards, detects game-over states, and executes the agent's actions.
4.  **Action Module:** Simulates physical keyboard strokes to interact with the game application.
5.  **Training Pipeline:** Manages the continuous interaction between the CNN-based agent and the environment over thousands of episodes to optimize the policy network.

## Key Learning Concepts

- **Algorithm:** Proximal Policy Optimization (PPO) for stable and efficient reinforcement learning.
- **Rewards:** Positive feedback for surviving and scoring points; negative feedback for hitting obstacles.
- **Metrics:** Mean Episode Reward, Episode Length, Best Score, Reward Variance, and Convergence Speed.

## Project Structure (Inferred)

```
TIMBERMAN/
├── BIAI_KartaProjektu.pdf          # Project Charter
├── prezentacja_timerman_ai.pdf      # Project Presentation
├── GEMINI.md                       # This file (Instructional context)
└── [TODO: src/]                    # Source code directory (to be implemented)
```

## Building and Running

*Note: The implementation is in progress. The following are planned commands based on the selected technology stack.*

- **Environment Setup:**
  ```bash
  pip install opencv-python mss stable-baselines3 torch gymnasium pygame-ce
  ```
- **Training the Agent:**
  ```bash
  # TODO: Implement training script (e.g., python train.py)
  ```
- **Running the Agent:**
  ```bash
  # TODO: Implement inference script (e.g., python run_agent.py)
  ```

## Development Conventions

- **Environment Standardization:** All environment interactions must follow the Gymnasium API standard.
- **Modular Design:** Keep perception, preprocessing, and RL logic separated.
- **Visual Debugging:** Use `pygame-ce` or OpenCV windows to visualize the agent's perception and decision-making during development.
