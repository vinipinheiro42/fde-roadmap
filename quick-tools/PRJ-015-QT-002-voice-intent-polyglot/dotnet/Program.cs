static string Intent(string text)
{
    var lowered = text.ToLowerInvariant();
    if (lowered.Contains("contest")) return "contestacao";
    if (lowered.Contains("saldo")) return "saldo";
    return "humano";
}

if (Intent("quero contestar") != "contestacao") throw new Exception("contestacao");
if (Intent("qual o saldo") != "saldo") throw new Exception("saldo");
if (Intent("oi") != "humano") throw new Exception("humano");
Console.WriteLine("dotnet_intent_ok");
