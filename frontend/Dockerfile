FROM node:22-bookworm-slim@sha256:c88745c2d38bc82ba20d2bdfdb18423b1d2b8968dbcfc6dbae140044ed14b31e AS build
WORKDIR /opt/app
COPY package.json package-lock.json ./
RUN npm ci
ARG VITE_LEAD_ENDPOINT=""
ARG VITE_LEAD_ENABLED=false
ARG VITE_PRIVACY_APPROVED=false
ENV VITE_LEAD_ENDPOINT=$VITE_LEAD_ENDPOINT \
    VITE_LEAD_ENABLED=$VITE_LEAD_ENABLED \
    VITE_PRIVACY_APPROVED=$VITE_PRIVACY_APPROVED
COPY tsconfig*.json vite.config.ts index.html ./
COPY src/ ./src/
COPY public/ ./public/
COPY scripts/ ./scripts/
RUN npm run build

FROM nginx:stable-alpine@sha256:83cc137be6094da4a311e2882a048eb15d463ff06250f4c05dd611d27468bdce AS runtime
ARG SOURCE_REVISION
LABEL org.opencontainers.image.title="SUDEO frontend" \
      org.opencontainers.image.revision="$SOURCE_REVISION" \
      ru.sudeo.project="sudeo-frontend"
COPY ci-cd/nginx.conf /etc/nginx/nginx.conf
COPY --from=build /opt/app/docs/ /usr/share/nginx/html/
USER 10001:10001
EXPOSE 8080
HEALTHCHECK --interval=5s --timeout=3s --start-period=5s --retries=6 \
    CMD wget -q -O /dev/null http://127.0.0.1:8080/healthz || exit 1
ENTRYPOINT ["nginx"]
CMD ["-g", "daemon off;"]
