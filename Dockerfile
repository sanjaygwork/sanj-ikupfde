# work in conjunction with .dockerignore file
FROM python:3.12-slim

# Maintainer info (Optional)
LABEL maintainer="sanj-ik@interviewkickstart.com"

ENV PYTHONDONTWRITEBYTECODE=1     PYTHONUNBUFFERED=1


WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

RUN chmod +x start.sh



# Expose port 8080 to access the server ???
EXPOSE 5000

# Start your main py app - test comment

CMD ["./start.sh"]


