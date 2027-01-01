#!/usr/bin/env bash
set -euo pipefail
root="$(cd "$(dirname "$0")/.." && pwd)"
jar="$root/java/postgresql.jar"
if [ ! -f "$jar" ]; then
  curl -fsSL -o "$jar" https://repo1.maven.org/maven2/org/postgresql/postgresql/42.7.4/postgresql-42.7.4.jar
fi
(cd "$root/java" && javac -cp postgresql.jar Connector.java && java -cp .:postgresql.jar Connector)
dotnet run --project "$root/dotnet/Connector.csproj"
python3 "$root/scripts/check_contract.py"
