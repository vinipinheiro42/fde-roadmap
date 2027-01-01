using System.Text.Json;
using Confluent.Kafka;

var builder = WebApplication.CreateBuilder(args);
var app = builder.Build();
app.MapGet("/health", () => Results.Ok(new { status = "ok", runtime = "dotnet" }));

if (args.Contains("--consume"))
{
    var conf = new ConsumerConfig
    {
        BootstrapServers = "127.0.0.1:9092",
        GroupId = "dotnet-contract",
        AutoOffsetReset = AutoOffsetReset.Earliest,
    };
    using var consumer = new ConsumerBuilder<Ignore, string>(conf).Build();
    consumer.Subscribe("dispute-contract");
    var accepted = new List<string>();
    var deadline = DateTime.UtcNow.AddSeconds(8);
    while (DateTime.UtcNow < deadline)
    {
        try
        {
            var result = consumer.Consume(TimeSpan.FromMilliseconds(400));
            if (result?.Message?.Value is null) continue;
            using var doc = JsonDocument.Parse(result.Message.Value);
            if (!doc.RootElement.TryGetProperty("event_id", out var id) || !doc.RootElement.TryGetProperty("amount", out _))
                continue;
            var eventId = id.GetString();
            if (eventId is not null && !accepted.Contains(eventId)) accepted.Add(eventId);
        }
        catch (ConsumeException)
        {
            break;
        }
    }
    File.WriteAllText("/tmp/dotnet-accepted.json", JsonSerializer.Serialize(accepted));
    Console.WriteLine("dotnet_consume_ok");
    return;
}

app.Run("http://127.0.0.1:8097");
