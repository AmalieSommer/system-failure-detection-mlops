from pathlib import Path
from torch.utils.data import Dataset

import typer
import librosa
import os


class MIMII_Data(Dataset):
    """The Malfunctioning Industrial Machine Investigation and Inspection (MIMII) dataset."""

    def __init__(self, data_dir, target_sr=16000, target_len=160000) -> None:
        """
        Args:
            data_dir (str): Path to the specific machine type folder (e.g., '.../valve').
            target_sample_rate (int): Resample audio to this rate (Default 16000 for Cnn14_16k).
            target_length (int): Fixed number of samples (10s * 16k = 160,000).
        """
        self.data_dir = data_dir
        self.target_sr = target_sr
        self.target_length = target_len

    def __len__(self) -> int:
        """Return the length of the dataset."""
        return len(self.annotations())

    def __getitem__(self, index: int):
        """Return a given sample from the dataset."""
        dataset = self.annotations()
        return dataset[index]

    def annotations(self):
        """
        Traverse the data directory for all sub-directories to generate data annotations, e.g.
        valve -> id_00 -> normal -> .wav
        """
        records = []

        if not os.path.exists(self.data_dir):
            print('Directory does not exist.') # E.g. could not find ../data

        machine_ids = [id for id in os.listdir(self.data_dir) if os.path.isdir(os.path.join(self.data_dir, id))]

        for machine in machine_ids:
            machine_path = os.path.join(self.data_dir, machine)
            normal_abnormal = [folder for folder in os.listdir(machine_path) if os.path.isdir(os.path.join(machine_path, folder))]

            for folder in normal_abnormal:
                status_folder_path = os.path.join(machine_path, folder)
                status_files = [file for file in os.listdir(status_folder_path) if os.path.isfile(os.path.join(status_folder_path, file))]

                # Add to a records list:
                for file in status_files:
                    records.append({
                        "machine": machine,
                        "status": folder,
                        "file": file
                    })
        
        return records


    def preprocess(self, output_folder: Path) -> None:
        """Preprocess the raw data and save it to the output folder."""


def preprocess(data_path: Path, output_folder: Path) -> None:
    print("Preprocessing data...")
    

