# Node.js Hello World Frontend

A simple Node.js Express application with a beautiful frontend.

## Features

- 🚀 Express.js server
- 📱 Responsive HTML frontend
- 🎨 Modern CSS styling
- 🔄 Interactive API calls
- 📊 JSON API endpoints

## Quick Start

1. **Install dependencies:**
   ```bash
   cd frontend
   npm install
   ```

2. **Run the application:**
   ```bash
   npm start
   ```
   
   Or for development with auto-reload:
   ```bash
   npm run dev
   ```

3. **Open in browser:**
   ```
   http://localhost:3000
   ```

## API Endpoints

- `GET /` - Serves the main HTML page
- `GET /api/hello` - Returns a hello world JSON message
- `GET /api/status` - Returns server status information

## Project Structure

```
frontend/
├── app.js              # Main Express application
├── package.json        # Node.js dependencies and scripts
├── public/
│   └── index.html      # Frontend HTML with CSS and JavaScript
└── README.md          # This file
```

## Development

The app runs on port 3000 by default. You can change this by setting the `PORT` environment variable:

```bash
PORT=8080 npm start
```
