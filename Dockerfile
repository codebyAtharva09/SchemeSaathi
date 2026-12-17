# Live search for Scheme Saathi on any Docker host (Render, Hugging Face Spaces, a VM).
# The API key comes from the host's secret BHARATGEN_API_KEY: it is never in the image or sent to the browser.
FROM node:20-slim AS web
WORKDIR /w
COPY src/web-react/package.json src/web-react/package-lock.json ./
RUN npm ci --no-audit --no-fund
COPY src/web-react/ ./
RUN npm run build

FROM python:3.11-slim
RUN pip install --no-cache-dir numpy httpx python-dotenv
WORKDIR /app
COPY src/search.py src/embed_client.py src/
COPY src/server/app.py src/server/
COPY src/data/ src/data/
COPY src/cache/index.npy src/cache/index_meta.json src/cache/config.json src/cache/
COPY --from=web /w/dist src/web-react/dist
ENV PORT=10000
EXPOSE 10000
CMD ["sh", "-c", "python src/server/app.py --host 0.0.0.0 --port ${PORT}"]
