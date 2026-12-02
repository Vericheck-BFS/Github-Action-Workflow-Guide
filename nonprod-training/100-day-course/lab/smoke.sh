#!/usr/bin/env bash
set -eu
curl --fail --silent --show-error "$1/ready"
