## Importing subprocess and sys to install packages
from inspect import _void
import subprocess
import sys


## Importing pypdf to read pdf files
try:
    __import__("pypdf")
except ImportError:
    print(f"pypdf not found. Installing now...")
    subprocess.check_call([sys.executable, "-m", "pip", "install", "pypdf"])
    print(f"pypdf successfully installed!")
else:
    print(f"pypdf already installed!")


try:
    
    __import__("psutil")
except ImportError:
    print(f"psutil not found. Installing now...")
    
    subprocess.check_call([sys.executable, "-m", "pip", "install", "psutil"])
    print(f"psutil successfully installed!")

else:
    print(f"psutil already installed!")

try:
    
    __import__("ollama")
except ImportError:
    print(f"ollama not found. Installing now...")
    
    subprocess.check_call([sys.executable, "-m", "pip", "install", "ollama"])
    print(f"ollama successfully installed!")
else:
    print(f"ollama already installed!")

# Importing Psutil 

import ollama

try:
    ollama.pull("qwen3.5")
    print(f"qwen3.5 successfully pulled!")
except Exception as e:
    print(f"qwen3.5 not found. Installing now...")
    ollama.pull("qwen3.5")
    print(f"qwen3.5 successfully pulled!")
