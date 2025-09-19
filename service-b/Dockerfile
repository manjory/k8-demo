From python:3.11-slim
WORKDIR /second-app
COPY second-app.py requirements.txt ./
RUN python -m pip install --no-cache-dir -r requirements.txt
ENV PYTHONBUFFERRED=1
EXPOSE 5002
# app.run(host="0.0.0.0", port=5002)
CMD ["python","second-app.py"]
