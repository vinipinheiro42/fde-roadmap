using Confluent.Kafka;

var conf = new ConsumerConfig
{
    BootstrapServers = "127.0.0.1:9092",
    GroupId = "dotnet-redacted-" + Guid.NewGuid().ToString("N"),
    AutoOffsetReset = AutoOffsetReset.Earliest,
};
using var consumer = new ConsumerBuilder<Ignore, string>(conf).Build();
consumer.Subscribe("dispute-redacted");
var deadline = DateTime.UtcNow.AddSeconds(8);
string seen = null;
while (DateTime.UtcNow < deadline)
{
    var result = consumer.Consume(TimeSpan.FromMilliseconds(400));
    if (result?.Message?.Value is null) continue;
    seen = result.Message.Value;
    break;
}
if (seen is null || seen.Contains("4111") || !seen.Contains("[cartao]"))
{
    Console.Error.WriteLine(seen);
    return 1;
}
Console.WriteLine("dotnet_redacted_ok");
return 0;
