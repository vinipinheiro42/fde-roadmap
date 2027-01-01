type Case = { id: string; status: string };

export function Portal({ cases }: { cases: Case[] }) {
  return (
    <ul>
      {cases.map((item) => (
        <li key={item.id}>
          {item.id} {item.status}
        </li>
      ))}
    </ul>
  );
}
