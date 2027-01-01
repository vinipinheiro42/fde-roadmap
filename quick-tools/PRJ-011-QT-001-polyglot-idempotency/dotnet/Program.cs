var seen = new HashSet<string>();
bool ApplyOnce(string key) => seen.Add(key);

if (!ApplyOnce("k1") || ApplyOnce("k1"))
{
    throw new Exception("idempotency");
}
Console.WriteLine("dotnet_ok");
