from fastapi import FastAPI
import instaloader

app = FastAPI()

@app.get("/followers/{username}")
def followers(username: str):
    loader = instaloader.Instaloader()
    profile = instaloader.Profile.from_username(loader.context, username)
    return {
        "username": username,
        "followers": profile.followers
    }
