# House_Party
A music app that lets you create or join listening parties with your friends. This project was last updated in December 2026 and is no longer maintained.

![banner_image](https://i.imgur.com/S8I1QNd.png)

## Technologies Used
* HTML/JS/CSS
* Bootstrap
* React.js
* Material-UI
* Python
* Django
* SQL
* Spotify API

## Image Gallery
![Greek Tragedy](https://i.imgur.com/Sp3PZLF.png)
---
![JJK Theme](https://i.imgur.com/mjyX2hq.png)
---
![Create Info](https://i.imgur.com/40MJU9n.png)
---
![Join Info](https://i.imgur.com/3b4DLpl.png)
---
![Join Room](https://i.imgur.com/16cbukD.png)
---

## Running It Yourself
No keys are included. You need your own Spotify app from the [Spotify dashboard](https://developer.spotify.com/dashboard), with `http://127.0.0.1:8000/spotify/redirect` added as a redirect URI.

Copy `house_party/.env.example` to `house_party/.env` and fill it in, then:

```bash
cd house_party
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Open http://127.0.0.1:8000. To change the frontend, run `npm ci` and `npm run build` in `house_party/frontend`.

This project is set up for local use. Before hosting it, set `DEBUG=False` and fill in `ALLOWED_HOSTS` in `settings.py`.

## Credits
**Project Inspiration** - Variation on ["Django & React - Full Stack Web App Tutorial"](https://www.youtube.com/watch?v=JD-age0BPVo&list=PLzMcBGfZo4-kCLWnGmK0jUBmGLaJxvi4j) by [Tech With Tim](https://www.youtube.com/@TechWithTim)