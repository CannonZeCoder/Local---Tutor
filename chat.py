import json
import subprocess
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path

import ollama
import wikipediaapi


message_history = []



while True:
    user_input = input("You: ")
    if "math"or"maths"or"algebra"or"geometry"or"trigonometry"or"calculus"or"statistics"or"probability"or"linear algebra"or"discrete mathematics"or"real analysis"or"complex analysis"or"differential equations"or"partial differential equations"or"numerical analysis"or"optimization"or"linear programming"or"integer programming"or"dynamic programming"or"combinatorial optimization"or"graph theory"or"network flow"or"transportation problems"or"inventory management"or"queuing theory"or"simulation"or"decision theory"or"game theory"or"social choice theory"or"information theory"or"error-correcting codes"or"cryptography"or"computer science"or"computer engineering"or"software engineering"or"database management"or"data mining"or"data visualization"or"data analysis"or"data science"or"coding"or "leetcode" or "code"or "artificial intelligence"or"machine learning"or"deep learning"or"natural language processing"or"computer vision"or"robotics"or"automation"or"control systems"or"signal processing"or"image processing"or"audio processing"or"video processing"or"speech recognition"or"natural language generation"or"natural language understanding"or"natural language processing"or"computer vision"or"robotics"or"automation"or"control systems" in user_input.lower():
        response = ollama.chat(
            model="qwen3.5",
            messages=[{'role': 'user', 'content': user_input}],
            options={'num_ctx': 32768, 'temperature': 0.2}  
        )
    else:
        response = ollama.chat(
            model="qwen3.5",
            messages=[{'role': 'user', 'content': user_input}],
            options={'num_ctx': 32768, 'temperature': 0.5}  
        )

    # Print the model's text response
    print(response['message']['content'])
    message_history.append({'role': 'user', 'content': user_input})
    message_history.append({'role': 'assistant', 'content': response['message']['content']})