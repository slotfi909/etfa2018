FROM python:3.9-slim
RUN pip install pymodbus==1.5.2
RUN pip install six 
COPY server.py /app/server.py
WORKDIR /app
# Run the server; Docker will handle port 502 mapping
CMD ["python", "server.py"]
