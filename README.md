# Questionaire as Part of the Thesis Designing a LLM-based Enterprise Data Assistant with Embedded Learning Support of Niklas Wagner

For the following, the current path is 
```
thesis_nwagner/04_Implementation/02_myquestionaire
```

### ⚙️ Adapt the .env file to specify environment variables
```
HOST=0.0.0.0
LISTEN_PORT=8081
DA_URL=https://www. .../
PP_URL=https://www. .../
END_URL=https://www..../
```

### 🐳 First, we create the docker container
```
docker build -t gert-mac .
```

### 👟 Next, we run the container and listen to port 8081 and insert the .env
```
docker run --rm -d -p 8081:8081/tcp --env-file .env gert-mac:latest
```

### 🕸️ Finally, we open the questionaire in the web browser and start the survey
```
http://localhost:8081/demo
```

### 🏫 To finally start the real questionaire, we need to set up a room in our oTree survey
1. Click Room: Room for live demo (no participant labels)
2. Choose session config: survey
3. Define number of participants: e.g. 120
4. Create Room: Click the Create Button
5. Provide participants the Room-Wide URL
6. Status of the questionaire: Under Data, the results of the participants appear

---

### 💾 Store a docker image

```
docker save questionaire-app:latest | gzip > questionaire-app.tar.gz; 
```

### 💡 Load a docker image 
```
docker image load -i questionaire-app.tar.gz
```