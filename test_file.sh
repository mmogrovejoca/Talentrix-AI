#!/bin/bash

if [ -s "SYSTEM_PROMPT.md" ]; then
  echo "TEST PASSED: SYSTEM_PROMPT.md exists and is not empty."
else
  echo "TEST FAILED: SYSTEM_PROMPT.md is missing or empty."
fi
