#!/usr/bin/env bash
# Started in Terminal by the "Plot Lab Dashboard" app. macOS does not let a homemade app read folders on
# the Desktop, but Terminal can, so the app hands the start-up to Terminal.
bash "$(dirname "$0")/open_dashboard.sh" && echo "Plot Lab Dashboard is running. You can close this window."
