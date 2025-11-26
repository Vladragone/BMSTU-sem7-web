#!/bin/bash
for i in {1..100}; do
  backend=$(curl -sI -H "Connection: close" http://localhost/api/v1/faqs | grep -i "X-Backend" | awk '{print $2}')
  echo "$i => $backend"
done
