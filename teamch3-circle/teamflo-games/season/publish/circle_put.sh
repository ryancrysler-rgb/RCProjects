#!/bin/bash
# Usage: circle_put.sh <local file> <content-type> <md5 base64> '<presigned url>'  -> prints HTTP status
curl -s -o /dev/null -w "%{http_code}\n" -X PUT -H "Content-Type: $2" -H "Content-MD5: $3" --data-binary @"$1" "$4"
