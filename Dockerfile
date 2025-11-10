FROM python:3.10-slim

RUN apt-get update && apt-get install -y \
    wget curl unzip gnupg \
    libx11-6 libx11-xcb1 libxcomposite1 libxcursor1 libxdamage1 \
    libxext6 libxfixes3 libxi6 libxrandr2 libxrender1 libxss1 \
    libxtst6 libcups2 libnss3 libatk1.0-0 libatk-bridge2.0-0 \
    libgbm1 libasound2 libpangocairo-1.0-0 libpango-1.0-0 \
    libgtk-3-0 fonts-liberation \
    && rm -rf /var/lib/apt/lists/*

# Устанавливаем Chrome
RUN wget -q -O /tmp/google-chrome.deb https://dl.google.com/linux/direct/google-chrome-stable_current_amd64.deb \
    && apt-get update && apt-get install -y /tmp/google-chrome.deb \
    && rm /tmp/google-chrome.deb

WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .

# Создаём директорию для Allure
RUN mkdir -p /app/allure-results

ENV DISPLAY=:99
ENV PYTHONUNBUFFERED=1

CMD ["pytest", "-v", "--alluredir=allure-results"]