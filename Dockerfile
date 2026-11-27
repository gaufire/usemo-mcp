FROM node:22-alpine

RUN npm install -g @usemo.com/sdk@0.1.1

ENTRYPOINT ["usemo-mcp"]
