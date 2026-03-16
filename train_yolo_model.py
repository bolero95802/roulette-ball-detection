# train_yolo_model.py

import os
import yaml
from ultralytics import YOLO

class RouletteModelTrainer:
    def __init__(self, config_path):
        self.config_path = config_path
        self.model = None
        self.dataset = None

    def load_dataset(self, dataset_dir):
        """ Load dataset for training YOLOv8 model. """
        if os.path.exists(dataset_dir):
            self.dataset = dataset_dir
            print(f"Dataset loaded from: {self.dataset}")
        else:
            raise FileNotFoundError(f"Dataset directory {dataset_dir} does not exist.")

    def prepare_dataset(self):
        """ Prepare dataset by reading configuration. """
        if self.dataset:
            with open(self.config_path, 'r') as stream:
                config = yaml.safe_load(stream)
                print(f"Configuration loaded: {config}")
                # Additional dataset preparation logic here
        else:
            raise ValueError("Dataset not loaded. Please load the dataset first.")

    def train(self):
        """ Train YOLOv8 model on the loaded dataset. """
        if self.dataset:
            self.model = YOLO('yolov8n.pt')  # Load a pre-trained model
            self.model.train(data=self.dataset, epochs=100)
            print("Model training complete.")
        else:
            raise ValueError("Dataset not loaded. Please load the dataset and prepare it first.")

    def validate(self):
        """ Validate the trained model. """
        if self.model:
            results = self.model.val()  # Validate model
            print(f"Validation results: {results}")
        else:
            raise ValueError("Model not trained yet. Please train the model first.")

# Example usage:
# trainer = RouletteModelTrainer(config_path='config.yaml')
# trainer.load_dataset('path/to/roulette_ball_dataset')
# trainer.prepare_dataset()
# trainer.train()
# trainer.validate()
