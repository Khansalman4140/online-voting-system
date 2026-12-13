
# ==========================================
# Stage 1: Build React Application
# ==========================================

FROM node:20-alpine AS build

WORKDIR /app

# Copy package files first for dependency caching
COPY frontend/package*.json ./

# Install exact dependencies from package-lock.json
RUN npm ci

# Copy frontend source code
COPY frontend/ .

# Build production-ready React application
RUN npm run build


# ==========================================
# Stage 2: Production Nginx Server
# ==========================================

FROM nginx:alpine AS production

# Remove default Nginx website configuration
RUN rm /etc/nginx/conf.d/default.conf

# Copy custom Nginx configuration
COPY nginx/nginx.conf /etc/nginx/conf.d/default.conf

# Copy React production build from Stage 1
COPY --from=build /app/dist /usr/share/nginx/html

# Nginx listens on port 80
EXPOSE 80

# Keep Nginx running in foreground
CMD ["nginx", "-g", "daemon off;"]
