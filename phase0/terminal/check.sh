#!/bin/bash

set -x
  if [ -f "$1" ]; then
      echo "File $1 exists"
  else
      echo "this file does not exist"
  fi
