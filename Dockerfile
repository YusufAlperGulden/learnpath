# Unified single-service cloud Dockerfile (used by Render Blueprint `render.yaml`)
# Builds the React SPA and bundles it into the FastAPI + Uvicorn image on a single HTTPS URL.
# Stages are ordered sequentially (`COPY --from=frontend-build` before `pip install`) with
# bounded V8 heap so BuildKit never runs `tsc + vite` and `pip install` concurrently in 1–2 GB CI/PaaS builders.

FROM node:22-alpine AS frontend-build
WORKDIR /frontend
ENV NODE_OPTIONS="--max-old-space-size=1024"
COPY frontend/package.json frontend/package-lock.json* ./
RUN npm ci --no-audit --no-fund
COPY frontend/ ./
ENV VITE_API_BASE_URL=/api/v1
RUN npm run build

FROM python:3.13-slim
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1 \
    STATIC_DIST_DIR=/app/static_dist

WORKDIR /app
COPY --from=frontend-build /frontend/dist /app/static_dist
COPY backend/requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt

COPY backend/ ./

EXPOSE 8000
CMD ["python", "-m", "scripts.start_server"]
