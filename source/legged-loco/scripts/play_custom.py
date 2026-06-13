import gymnasium as gym
import os

from omni.isaac.lab.envs import ManagerBasedRLEnvCfg
from omni.isaac.lab_tasks.utils import parse_env_cfg

def open_usd_with_env(file_path):
    """Open a USD file using Isaac Lab environment."""
    try:
        # Parse environment configuration
        env_cfg = ManagerBasedRLEnvCfg()
        env_cfg.scene.stage_file = file_path

        # Create the environment
        env = gym.make("Isaac-Lab-Env", cfg=env_cfg)
        print(f"Successfully opened USD file in environment: {file_path}")

        # Reset the environment
        env.reset()

        # Close the environment
        env.close()
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    # Replace with the path to your USD file
    usd_file_path = "c:\\Users\\sanja\\Documents\\IsaacLab\\source\\legged-loco\\scripts\\go2_custom_nav.usd"
    open_usd_with_env(usd_file_path)