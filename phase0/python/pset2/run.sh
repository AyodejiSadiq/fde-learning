#!/bin/bash

if "$@"; then      # try whatever i was asked to do ... did it work?
    echo "PASS"    # yes so say PASS
else
    echo "FAIL"    # no say FAIL

fi