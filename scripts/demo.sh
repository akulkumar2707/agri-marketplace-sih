#!/bin/bash
# One command: start server + test API (for Claude's cooperatives demo)

cd "$(dirname "$0")/.."

echo "🛑 Stopping old server..."
pkill -f "node backend/server.js" 2>/dev/null
sleep 1

echo "🚀 Starting server on port 5001..."
node backend/server.js &
SERVER_PID=$!
sleep 2

if ! curl -s http://localhost:5001/api/health > /dev/null; then
  echo "❌ Server failed to start. Run: npm install"
  kill $SERVER_PID 2>/dev/null
  exit 1
fi

echo "✅ Server is running!"
echo ""
echo "📡 Testing cooperatives register (Claude's command)..."
echo ""

curl -s -X POST http://localhost:5001/api/cooperatives/register \
  -H "Content-Type: application/json" \
  -d '{"name":"Nashik Tomato","manager_name":"Priya","manager_phone":"9876543210","location_lat":31.5497,"location_lng":74.3436}'

echo ""
echo ""
echo "✅ DONE! Server still running in background (port 5001)."
echo "   Take a screenshot of the JSON above."
echo "   To stop server later: pkill -f 'node backend/server.js'"
