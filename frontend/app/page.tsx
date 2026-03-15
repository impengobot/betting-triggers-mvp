async function getData() {
  const base = process.env.NEXT_PUBLIC_API_BASE || 'http://localhost:8000';
  const [health, priors, games] = await Promise.all([
    fetch(`${base}/health`, { cache: 'no-store' }).then((r) => r.json()),
    fetch(`${base}/priors`, { cache: 'no-store' }).then((r) => r.json()),
    fetch(`${base}/games/sample`, { cache: 'no-store' }).then((r) => r.json()),
  ]);
  return { health, priors, games };
}

export default async function Home() {
  const { health, priors, games } = await getData();

  return (
    <main style={{ fontFamily: 'sans-serif', padding: 24 }}>
      <h1>Betting Triggers MVP</h1>
      <p>API health: {health.ok ? 'OK' : 'DOWN'}</p>
      <h2>Sample Games</h2>
      <pre>{JSON.stringify(games, null, 2)}</pre>
      <h2>Seed Priors</h2>
      <pre>{JSON.stringify(priors, null, 2)}</pre>
    </main>
  );
}
