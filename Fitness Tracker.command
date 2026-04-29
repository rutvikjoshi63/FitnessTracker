#!/bin/bash
# Fitness Tracker — double-click to launch
# Close this window to stop the server.

cd /Users/rjoshi/Documents/FitnessTracker/tracker

# Kill any old instance
lsof -ti:5001 | xargs kill 2>/dev/null
sleep 0.5

# Start server in background
python3 -c "from app import app; app.run(port=5001, use_reloader=False)" &
SERVER_PID=$!

# Wait for server to be ready, then open browser
sleep 1
open http://localhost:5001

echo ""
echo "  ✦ Fitness Tracker is running at http://localhost:5001"
echo "  ✦ Close this window to stop the server."
echo ""

# Keep alive until window is closed
wait $SERVER_PID
