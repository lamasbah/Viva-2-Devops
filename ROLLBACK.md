# Docker Rollback Procedure

## Purpose
This procedure demonstrates how to restore a previous working version of the Evolving Ltd Customer Support Portal using Docker image versioning.

## 1. Create a backup
```bash
docker tag evolving-support-app:latest evolving-support-app:v1
```

## 2. Build an updated version
```bash
docker build -t evolving-support-app:v2 .
```

## 3. Deploy version 2
```bash
docker stop evolving-support-container
docker rm evolving-support-container
docker run -d -p 15000:15000 --name evolving-support-container evolving-support-app:v2
```

## 4. Verify version 2
```bash
curl http://localhost:15000/health
```

Expected response:
```json
{"status":"healthy","version":"v2"}
```

## 5. Roll back to version 1
```bash
docker stop evolving-support-container
docker rm evolving-support-container
docker run -d -p 15000:15000 --name evolving-support-container evolving-support-app:v1
```

## 6. Verify rollback
```bash
curl http://localhost:15000/health
```

Expected response:
```json
{"status":"healthy"}
```

## Outcome
The rollback was successfully tested. The original application version was restored and its health endpoint returned a healthy status.
