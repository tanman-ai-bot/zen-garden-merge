# Zen Garden: Merge & Bloom

🌸 A relaxing merge-2 idle game with social features

## Quick Start

### Local Development (SQLite - No setup required)

```bash
# Backend
cd backend
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload

# Mobile (new terminal)
cd mobile
flutter pub get
flutter run
```

### Docker (PostgreSQL)

```bash
docker-compose up -d
```

## Project Structure

```
zen-garden-merge/
├── mobile/          # Flutter app
├── backend/         # FastAPI + SQLite/PostgreSQL
├── shared/          # Common types
└── docs/            # GDD, assets
```

## Tech Stack

- **Mobile:** Flutter + Riverpod
- **Backend:** FastAPI + SQLAlchemy
- **Database:** SQLite (local) / PostgreSQL (docker)
- **Animations:** Rive / Lottie

## License

MIT
