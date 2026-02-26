# CUDA-enabled Dockerfile for Ollama GPU profile
FROM nvidia/cuda:12.2.0-base-ubuntu22.04

# Install dependencies
RUN apt-get update && apt-get install -y \
    curl \
    git \
    build-essential \
    python3 \
    python3-pip \
    zstd \
    && rm -rf /var/lib/apt/lists/*


# Install Ollama (replace with actual GPU build instructions if needed)
RUN curl -fsSL https://ollama.com/install.sh | bash

# Pull the correct Llama model before switching user
RUN ollama serve & \
    sleep 2 && \
    ollama pull llama3.2:3b && \
    pkill ollama

# Set up Ollama user and working directory
RUN useradd -ms /bin/bash ollama
WORKDIR /home/ollama
USER ollama

# Expose Ollama port
EXPOSE 11434

# Start Ollama server (adjust if different for GPU)
ENTRYPOINT ["/usr/local/bin/ollama"]
CMD ["serve"]
