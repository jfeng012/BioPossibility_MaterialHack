FROM python:3.12-slim

WORKDIR /app

RUN pip install --no-cache-dir turingdb

EXPOSE 6666

CMD ["turingdb", "start", "-i", "0.0.0.0", "-p", "6666", "-turing-dir", "/data"]
