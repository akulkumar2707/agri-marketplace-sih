#!/bin/bash
# Start server in background — stays on even if you close the terminal tab

cd "$(dirname "$0")/.."
LOG="/tmp/agri-marketplace-server.log"

pkill -f "node backend/server.js" 2>/dev/null
sleep 1

nohup node backend/server.js >> "$LOG" 2>&1 &
sleep 2

if curl -s http://localhost:5001/api/health > /dev/null; then
  echo "✅ Server is ON"
  echo "   Open in browser: http://localhost:5001"
  echo "   Health check:    http://localhost:5001/api/health"
  echo ""
  curl -s http://localhost:5001/api/health
  echo ""
else
  echo "❌ Failed to start. Run: npm install"
  echo "   Log: $LOG"
  exit 1
fi
