using Npgsql;

var cs = "Host=127.0.0.1;Port=5432;Username=fde;Password=fde;Database=sharing;Maximum Pool Size=4";
await using var ds = NpgsqlDataSource.Create(cs);
await using (var cmd = ds.CreateCommand("create table if not exists connector_events (idempotency_key text primary key, payload text not null)"))
    await cmd.ExecuteNonQueryAsync();
await using (var cmd = ds.CreateCommand("delete from connector_events where idempotency_key = 'evt-dotnet'"))
    await cmd.ExecuteNonQueryAsync();

async Task Upsert(string key)
{
    await using var cmd = ds.CreateCommand(
        "insert into connector_events(idempotency_key, payload) values ($1, $2) on conflict (idempotency_key) do nothing");
    cmd.Parameters.AddWithValue(key);
    cmd.Parameters.AddWithValue("contestacao");
    await cmd.ExecuteNonQueryAsync();
}

await Upsert("evt-dotnet");
await Upsert("evt-dotnet");
await Upsert("evt-shared");
await using (var cmd = ds.CreateCommand("select count(*) from connector_events where idempotency_key = 'evt-dotnet'"))
{
    var count = (long)(await cmd.ExecuteScalarAsync() ?? 0L);
    if (count != 1) throw new Exception("duplicate row");
}
Console.WriteLine("dotnet_connector_ok");
