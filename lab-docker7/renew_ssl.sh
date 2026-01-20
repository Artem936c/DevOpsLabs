#!/bin/bash
openssl req -x509 -nodes -days 365 -newkey rsa:2048 \
  -keyout ssl/nginx.key \
  -out ssl/nginx.crt \
  -subj "/C=RU/ST=Perm/L=Perm/O=Test/CN=localhost"

docker exec nginx-https nginx -s reload
