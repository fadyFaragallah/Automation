FROM python:3.12-slim

WORKDIR /app

# copy the dependencies list to the work directory
COPY requirements.txt .

# install the packages inside requirements.txt
RUN pip install --no-cache-dir -r requirements.txt

# copy the current code files (except those in dockerignore) to the work directory
COPY . .

#expose the port on which the application will run
EXPOSE 8003

CMD ["fastapi", "dev", "src", "--host", "0.0.0.0", "--port", "8003"]