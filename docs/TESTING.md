# Testing

```
pip install -r requirements-dev.txt
python -m playwright install chromium
python -m pytest tests/test_api.py
python -m pytest tests/test_browser.py
```

To use a Chromium that is already installed, set `CHROMIUM_PATH`. Tests use temporary data and never touch `data/`.

- `test_api.py`: registration, approval, referrals and the one-time bonus, points, simultaneous reviews, leaderboard ties, events, rewards, permissions on every admin route, request forgery, uploads, private data, two-step sign-in, backup and restore, and 600 members.
- `test_browser.py`: a complete member journey, every admin form, PNG and MP4 export, and phone layouts.
