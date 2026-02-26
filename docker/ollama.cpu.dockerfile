FROM ollama/ollama:latest

RUN ollama serve & \
    sleep 2 && \
    ollama pull llama3.2:3b && \
    pkill ollama

CMD ["serve"]
