#!/usr/bin/env bash
set -euo pipefail
root="$(cd "$(dirname "$0")/.." && pwd)"
python3 "$root/../PRJ-055-redact-kafka/publish.py" >/dev/null
dotnet run --project "$root/dotnet/Check.csproj" | tee /tmp/dotnet-redacted.log | grep dotnet_redacted_ok
jar_dir="$(mktemp -d)"
(cd "$jar_dir" && jar xf "$root/../PRJ-047-kafka-dotnet-java/java/target/prj047-0.1.0.jar" BOOT-INF/lib)
javac -cp "$jar_dir/BOOT-INF/lib/*" -d "$jar_dir" "$root/java/Check.java"
java -cp "$jar_dir:$jar_dir/BOOT-INF/lib/*" Check | grep java_redacted_ok
