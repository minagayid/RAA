FROM nginx:alpine
COPY frontend/index.html /usr/share/nginx/html/index.html
COPY frontend/public/ /usr/share/nginx/html/
COPY frontend/src/styles/globals.css /usr/share/nginx/html/styles.css
COPY frontend/nginx.conf /etc/nginx/conf.d/default.conf
RUN mkdir -p /usr/share/nginx/html/logo.svg || true
EXPOSE 3000
CMD ["nginx", "-g", "daemon off;"]
