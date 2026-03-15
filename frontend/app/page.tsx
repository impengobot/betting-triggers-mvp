'use client';

import { useMemo, useState } from 'react';

type EvalResult = {
  game_id: string;
  trigger: string;
  confidence: number;
  recommendation: string;
  reason: string;
};

export default function Home() {
  const [home, setHome] = useState('Vanderbilt');
  const [away, setAway] = useState('Arkansas');
  const [homeScore, setHomeScore] = useState(34);
  const [awayScore, setAwayScore] = useState(38);
  const [opener, setOpener] = useState(-2.5);
  const [live, setLive] = useState(1.5);
  const [result, setResult] = useState<EvalResult | null>(null);
  const [loading, setLoading] = useState(false);

  const payload = useMemo(
    () => ({
      game: {
        game_id: 'custom-game',
        home,
        away,
        home_score: homeScore,
        away_score: awayScore,
        minute: 20,
        neutral_site: true,
        venue_city: 'Nashville',
      },
      odds: {
        game_id: 'custom-game',
        opener_spread_home: opener,
        live_spread_home: live,
      },
      home_stats: {
        team: home,
        efg: 52,
        tov: 15,
        orb: 31,
        ftr: 34,
      },
      away_stats: {
        team: away,
        efg: 50,
        tov: 14,
        orb: 29,
        ftr: 31,
      },
    }),
    [home, away, homeScore, awayScore, opener, live]
  );

  const runEval = async () => {
    setLoading(true);
    setResult(null);
    try {
      const r = await fetch('/api/evaluate', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(payload),
      });
      const data = await r.json();
      setResult(data);
    } finally {
      setLoading(false);
    }
  };

  return (
    <main style={{ maxWidth: 900, margin: '0 auto', padding: 20, fontFamily: 'Inter, Arial, sans-serif' }}>
      <h1 style={{ marginBottom: 4 }}>Betting Triggers MVP</h1>
      <p style={{ marginTop: 0, color: '#555' }}>Live betting trigger simulator for tournament games</p>

      <section style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: 12, marginTop: 16 }}>
        <label>Home Team<input value={home} onChange={(e) => setHome(e.target.value)} style={inputStyle} /></label>
        <label>Away Team<input value={away} onChange={(e) => setAway(e.target.value)} style={inputStyle} /></label>
        <label>Home Score<input type="number" value={homeScore} onChange={(e) => setHomeScore(Number(e.target.value))} style={inputStyle} /></label>
        <label>Away Score<input type="number" value={awayScore} onChange={(e) => setAwayScore(Number(e.target.value))} style={inputStyle} /></label>
        <label>Opening Spread (Home)<input type="number" step="0.5" value={opener} onChange={(e) => setOpener(Number(e.target.value))} style={inputStyle} /></label>
        <label>Live Spread (Home)<input type="number" step="0.5" value={live} onChange={(e) => setLive(Number(e.target.value))} style={inputStyle} /></label>
      </section>

      <button onClick={runEval} disabled={loading} style={btnStyle}>
        {loading ? 'Evaluating...' : 'Run Trigger Evaluation'}
      </button>

      {result && (
        <section style={cardStyle}>
          <h2 style={{ marginTop: 0 }}>Recommendation</h2>
          <p><strong>Trigger:</strong> {result.trigger}</p>
          <p><strong>Confidence:</strong> {(result.confidence * 100).toFixed(1)}%</p>
          <p><strong>Action:</strong> {result.recommendation}</p>
          <p><strong>Why:</strong> {result.reason}</p>
        </section>
      )}

      <section style={cardStyle}>
        <h3 style={{ marginTop: 0 }}>What this app does now</h3>
        <ul>
          <li>Input live game + spread context</li>
          <li>Run rule-based betting trigger logic</li>
          <li>Return recommendation + confidence instantly</li>
        </ul>
      </section>
    </main>
  );
}

const inputStyle = {
  width: '100%',
  marginTop: 6,
  padding: 10,
  borderRadius: 8,
  border: '1px solid #ccc',
  boxSizing: 'border-box',
};

const btnStyle = {
  marginTop: 16,
  padding: '10px 14px',
  border: 0,
  borderRadius: 8,
  background: '#111',
  color: 'white',
  cursor: 'pointer',
};

const cardStyle = {
  marginTop: 16,
  padding: 14,
  borderRadius: 10,
  border: '1px solid #ddd',
  background: '#fafafa',
};
