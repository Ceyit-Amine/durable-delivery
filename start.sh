set -eu
temporal --version
temporal server start-dev --ip 127.0.0.1 --db-filename /tmp/temporal.db --headless >/tmp/server.log 2>&1 &
server=$!
trap 'kill "$server" 2>/dev/null || true' EXIT
for i in $(seq 1 40); do
    if temporal operator cluster health >/dev/null 2>&1; then
        "$@"
        exit 0
    fi
    if ! kill -0 "$server"; then break; fi
    sleep 1
done
tail /tmp/server.log
exit 1
