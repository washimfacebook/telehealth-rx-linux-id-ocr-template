# Telehealth Prescription Verification on Linux Python ID OCR

> Confirm the patient before a remote prescription is issued.

**Engine:** Document service, port 8082  
**Deployment:** On-premise Linux or Docker  
**Language:** Python  
**SDK repo:** [ID-Card-Passport-Recognition-SDK-Linux](https://github.com/FaceOnLive/ID-Card-Passport-Recognition-SDK-Linux)

## About the use case

Prescribers need to know the patient is present. Keep the consultation record separate from biometric results.

## Files

- `main.py`
- `sdk_client.py`
- `requirements.txt`

## Run it

1. Run `pip install -r requirements.txt`.
2. Start the document service on port 8082 and activate it.
3. Run `uvicorn main:app --port 8000`.

## How it works

```
Browser  ->  Backend (Python, :8000)  ->  FaceOnLive service (:8082)  ->  decision
```

The SDK does the biometric work on-premise. This project only moves data between the screen and the SDK and turns the result into a decision.

## Troubleshooting

- **`errorCode` not 0.** Check the status codes. `LICENSE_*` codes mean re-activate with a valid key.
- **Poor reads.** Use flat, evenly lit documents and test only with samples you have permission to use.

## Configuration

| Setting | Default | Purpose |
|---|---|---|
| `FACE_SDK_URL` | `http://127.0.0.1:8082` | Address of the on-premise service |

## Feedback

Found something off? Open an issue here. Engine questions belong in [ID-Card-Passport-Recognition-SDK-Linux](https://github.com/FaceOnLive/ID-Card-Passport-Recognition-SDK-Linux).
