# image is produced using dockerfile specs
FROM python:3.11-slim
WORKDIR /firstApp
COPY firstApp.py requirements.txt ./
RUN python -m pip install --no-cache-dir -r requirements.txt
ENV PYTHONUNBUFFERED=1
EXPOSE 5001
CMD ["python", "firstApp.py"]
