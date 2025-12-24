**Project**
 - **Name**: Task API (FastAPI simple notes service)
 - **Description**: A minimal FastAPI application that provides CRUD endpoints for notes.

**Requirements**
 - **Python**: 3.9+ recommended
 - **Dependencies**: listed in `pyproject.toml` (uses `fastapi`, `uvicorn`, `sqlalchemy`, `pydantic`).

**Quick Start**
 - **Create venv**: `python -m venv .venv`
 - **Activate venv**: `source .venv/bin/activate`
 - **Install deps**: use your preferred tool; example with pip and `pyproject.toml`/poetry or direct install:
	 - `pip install -r requirements.txt` (if you have a `requirements.txt`)
	 - or `pip install fastapi uvicorn sqlalchemy pydantic`

**Run (development)**
 - **Start**: `python main.py`
 - This runs `uvicorn` and serves the app at `http://0.0.0.0:8000` with reload enabled.

**API Endpoints**
 - **Base path**: `/`
 - **Create note**: `POST /notes`
	 - **Body (JSON)**: `{"title": "string", "description": "optional string"}`
	 - **Response**: `200 OK` with created note (fields: `id`, `title`, `description`, `created_at`)
	 - **cURL example**:
		 - `curl -X POST "http://127.0.0.1:8000/notes" -H "Content-Type: application/json" -d '{"title":"Buy milk","description":"2 litres"}'`

 - **List notes**: `GET /notes`
	 - **Response**: `200 OK` with JSON list of notes
	 - **cURL example**: `curl http://127.0.0.1:8000/notes`

 - **Get note by ID**: `GET /notes/{note_id}`
	 - **Response**: `200 OK` with the note or `404` if not found
	 - **cURL example**: `curl http://127.0.0.1:8000/notes/1`

 - **Update note**: `PUT /notes/{note_id}`
	 - **Body (JSON)**: `{"title":"updated title","description":"updated"}`
	 - **Response**: `200 OK` with updated note or `404` if not found
	 - **cURL example**:
		 - `curl -X PUT "http://127.0.0.1:8000/notes/1" -H "Content-Type: application/json" -d '{"title":"Updated","description":"New"}'`

 - **Delete note**: `DELETE /notes/{note_id}`
	 - **Response**: `200 OK` with a confirmation message or `404` if not found
	 - **cURL example**: `curl -X DELETE http://127.0.0.1:8000/notes/1`

**Data Model**
 - **Storage**: SQLite database at `./base.db` (configured in `app/database.py`).
 - **Note fields (model)**: `id` (int), `title` (string), `description` (string, optional), `completed` (bool, default false), `created_at` (ISO datetime string)
 - **Responses**: API response model returns `id`, `title`, `description`, `created_at`.

**Project Structure**
 - `main.py`: small runner that starts `uvicorn` (`app.app:app`).
 - `app/app.py`: FastAPI app and route definitions.
 - `app/models.py`: SQLAlchemy models.
 - `app/schema.py`: Pydantic request/response schemas.
 - `app/crud.py`: database CRUD helpers.
 - `app/database.py`: SQLAlchemy engine and session setup.
 - `app/deps.py`: dependency helpers (DB session provider).

**Notes & Next Steps**
 - The app creates DB tables automatically on startup (`Base.metadata.create_all`).
 - You may want to add tests, environment configuration, and a proper dependency manager (Poetry or `requirements.txt`).

**Help / Contributing**
 - Open an issue or pull request with improvements, bug fixes, or tests.

