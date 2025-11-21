# install_download_audio
import os
from datasets import load_dataset

# Creat directory for dataset
if not os.path.exists("./audio_dataset/next"):
    os.makedirs("next")

# Download dataset
#dataset = load_dataset("bond005/russian_emotional_speech")
dataset = load_dataset("Aniemore/resd")
dataset.save_to_disk("./next")

# Check dataset
print("Dataset downloaded successfully")
print(f"Number of samples: {len(dataset)}")
print(f"Number of train: {len(dataset['train'])}")
print(f"Number of test: {len(dataset['test'])}")

#ds = load_dataset("Aniemore/resd_annotated")