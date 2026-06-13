import os
import sys
import torch
import yaml

# Add the legged-loco source path to Python path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from legged_gym.runners import OnPolicyRunner
from legged_gym.envs import LeggedRobotCfg, LeggedRobot

def load_train_cfg(yaml_path):
    with open(yaml_path, 'r') as f:
        return yaml.safe_load(f)

def main():
    checkpoint_path = os.path.abspath("../logs/rsl_rl/go2_base/2025-04-29_16-57-41_XXX/model_1999.pt")
    print(f"Checkpoint path: {checkpoint_path}")

    if not os.path.exists(checkpoint_path):
        print(f"Error: Checkpoint file does not exist at {checkpoint_path}")
        return

    print("Loading the checkpoint...")
    checkpoint = torch.load(checkpoint_path, map_location=torch.device('cpu'))
    print("Checkpoint loaded successfully!")

    train_cfg_path = os.path.abspath("train_cfg.yaml")
    print(f"Loading train_cfg from {train_cfg_path}...")

    if not os.path.exists(train_cfg_path):
        print(f"Error: train_cfg.yaml not found at {train_cfg_path}")
        return

    train_cfg = load_train_cfg(train_cfg_path)
    print("train_cfg loaded successfully!")

    try:
        env_cfg = LeggedRobotCfg()
        env = LeggedRobot(env_cfg)
        
        runner = OnPolicyRunner(env, train_cfg)
        runner.actor.load_state_dict(checkpoint['model_state_dict'])
        print("Runner initialized and model loaded!")

        obs = env.get_observations()
        print("Initial observation:", obs)

        actions = runner.actor(obs)
        env.step(actions)

    except Exception as e:
        print(f"Error reconstructing the runner: {e}")

if __name__ == "__main__":
    main()
