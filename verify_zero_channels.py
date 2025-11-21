import torch
channels = 0
padded_channels = 0
if channels == 0:
    padded_channels = 1
    print("Channels 0 handled correctly, padded to 1")
elif channels not in (1, 2, 3, 4, 8, 16, 32, 64, 128, 256, 512):
    try:
        padded_channels = (1 << (channels - 1).bit_length()) - channels
        print(f"Channels {channels} padded by {padded_channels}")
    except ValueError as e:
        print(f"Error with channels {channels}: {e}")
