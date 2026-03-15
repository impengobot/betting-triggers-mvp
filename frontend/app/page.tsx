'use client';

import { useEffect, useMemo, useState } from 'react';

type Game = {
  game_id: string;
  home_team: string;
  away_team: string;
  book?: string;
  home_spread?: number | null;
  used_preferred?: boolean;
};

type EvalResult = {
  game_id: string;
  trigger: string;
  confidence: number;
  recommendation: string;
  reason: string;
};

type AlertItem = {
  ts: number;
  text: string;
  sent: boolean;
};

export default function Home() {
  const [games, setGames] = useState<Game[]>([]);
  const [selectedGameId, setSelectedGameId] = useState('');
  const [homeScore, setHomeScore] = useState(34);
  const [awayScore, setAwayScore] = useState(38);
  const [opener, setOpener] = useState(-2.5);
  const [live, setLive] = useState(1.5);
  const [result, setResult] = useState<EvalResult | null>(null);
  const [alerts, setAlerts] = useState<AlertItem[]>([]);
  const [loading, setLoading] = useState(false);
  const [status, setStatus] = useState('Loading live games...');

  const selectedGame = useMemo(
    () => games.find((g) => g.game_id === selectedGameId) || null,
    [games, selectedGameId]
  );

  const fetchLive = async () => {
    try {
      const [gamesRes, alertsRes] = await Promise.all([
        fetch('/api/live-summary', { cache: 'no-store' }),
        fetch('/api/alerts-history', { cache: 'no-store' }),
      ]);
      const g = await gamesRes.json();
      const a = await alertsRes.json();

      const list = g.games || [];
      setGames(list);
      setAlerts(a.items || []);

      if (!selectedGameId && list.length > 0) {
        setSelectedGameId(list[0].game_id);
      }
      setStatus(list.length ? `Live games loaded: ${list.length}` : 'No live games returned yet');
    } catch {
      setStatus('Could not load live feed (check API key/provider)');
    }
  };

  useEffect(() => {
    fetchLive();
    const id = setInterval(fetchLive, 15000);
    return () => clearInterval(id);
  }, []);

  useEffect(() => {
    if (selectedGame?.home_spread !== undefined && selectedGame?.home_spread !== null) {
      setLive(Number(selectedGame.home_spread));
    }
  }, [selectedGame?.home_spread]);

  const payload = useMemo(
    () => ({
      game: {
        game_id: selectedGame?.game_id || 'custom-game',
        home: selectedGame?.home_team || 'Home',
        away: selectedGame?.away_team || 'Away',
        home_score: homeScore,
        away_score: awayScore,
        minute: 20,
        neutral_site: true,
      },
      odds: {
        game_id: selectedGame?.game_id || 'custom-game',
        opener_spread_home: opener,
        live_spread_home: live,
      },
      home_stats: {
        team: selectedGame?.home_team || 'Home',
        efg: 52,
        tov: 15,
        orb: 31,
        ftr: 34,
      },
      away_stats: {
        team: selectedGame?.away_team || 'Away',
        efg: 50,
        tov: 14,
        orb: 29,
        ftr: 31,
      },
    }),
    [selectedGame, homeScore, awayScore, opener, live]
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
    <main style={{ maxWidth: 980, margin: '0 auto', padding: 20, fontFamily: 'Inter, Arial, sans-serif' }}>
      <h1 style={{ marginBottom: 4 }}>Betting Triggers MVP</h1>
      <p style={{ marginTop: 0, color: '#555' }}>{status}</p>

      <section style={cardStyle}>
        <h3 style={{ marginTop: 0 }}>Live Game Selector (auto-refresh 15s)</h3>
        <select
          value={selectedGameId}
          onChange={(e) => setSelectedGameId(e.target.value)}
          style={{ ...inputStyle, marginTop: 0 }}
        >
          <option value="">Select a game</option>
          {games.map((g) => (
            <option key={g.game_id} value={g.game_id}>
              {g.away_team} @ {g.home_team} {g.book ? `(${g.book})` : ''}
            </option>
          ))}
        </select>
        {selectedGame && (
          <p style={{ marginBottom: 0 }}>
            Selected spread (home): <b>{selectedGame.home_spread ?? 'N/A'}</b> | preferred book used:{' '}
            <b>{selectedGame.used_preferred ? 'yes' : 'fallback'}</b>
          </p>
        )}
      </section>

      <section style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: 12, marginTop: 12 }}>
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
          <h3 style={{ marginTop: 0 }}>Recommendation</h3>
          <p><strong>Trigger:</strong> {result.trigger}</p>
          <p><strong>Confidence:</strong> {(result.confidence * 100).toFixed(1)}%</p>
          <p><strong>Action:</strong> {result.recommendation}</p>
          <p><strong>Why:</strong> {result.reason}</p>
        </section>
      )}

      <section style={cardStyle}>
        <h3 style={{ marginTop: 0 }}>Alert History</h3>
        {alerts.length === 0 ? (
          <p style={{ margin: 0 }}>No alerts yet.</p>
        ) : (
          <ul style={{ margin: 0, paddingLeft: 18 }}>
            {alerts.slice().reverse().slice(0, 10).map((a, i) => (
              <li key={i} style={{ marginBottom: 8 }}>
                <div><b>{a.sent ? 'Sent' : 'Not sent'}</b> — {new Date(a.ts * 1000).toLocaleString()}</div>
                <div style={{ whiteSpace: 'pre-wrap' }}>{a.text}</div>
              </li>
            ))}
          </ul>
        )}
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
  boxSizing: 'border-box' as const,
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
