
### Dev env dependencies
- Homebrew
- VS Code
- Python 3.14
- FreeTDS
- OpenSSL@3
- dotnet-sdk@8
- az-cli

### Dev env setup
- python3 -m venv .venv
- source .venv/bin/activate
- pip install --upgrade pip
- pip install --pre --no-cache-dir -r requirements.txt
- dotnet tool install -g Microsoft.DataApiBuilder

### MCP Server setup
- dab init --database-type mssql --connection-string "@env('sql_conn_string')" --host-mode Production
- dab add Genre --source dbo.Genres --permissions "anonymous:read"
- dab add Movie --source dbo.Movies --permissions "anonymous:read"
- dab add Review --source dbo.Reviews --permissions "anonymous:read"
- dab update Movie --relationship "genre" --target.entity "Genre" --cardinality "one"
- dab update Review --relationship "movie" --target.entity "Movie" --cardinality "one"

### Azure setup
- Azure SQL Database
- Azure foundry AI