FROM python:3.12-slim

RUN mkdir /Koval
WORKDIR /Koval

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

CMD ["python", "gtrans3.py"]