in order to run docker container:
    docker build -t pymodbus-1.5.2-target .
    docker run  --restart always -p 502:502 --name pymodbus_sut pymodbus-1.5.2-target

then, run these commands:
    uv python install 3.9
    uv python pin 3.9
    uv venv --python 3.9
    source .venv/bin/activate
    uv pip install -r requirements.lock
    python mtf.py -i 127.0.0.1 -s -f
    python mtf.py -i 127.0.0.1 -z -f -t 2
