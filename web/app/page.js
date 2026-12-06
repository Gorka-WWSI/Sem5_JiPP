'use client';

import { useEffect, useState } from 'react';

export default function HomePage() {
  const [scores, setScores] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  async function loadLeaderboard() {
    try {
      const res = await fetch('/api/leaderboard?limit=15', { cache: 'no-store' });
      if (!res.ok) throw new Error('Błąd pobierania danych');
      const data = await res.json();
      setScores(data.leaderboard || []);
      setError(null);
    } catch (err) {
      setError('Nie udało się połączyć z bazą wyników.');
    } finally {
      setLoading(false);
    }
  }

  useEffect(() => {
    loadLeaderboard();
    const timer = setInterval(loadLeaderboard, 5000);
    return () => clearInterval(timer);
  }, []);

  return (
    <main style={{ maxWidth: 680, margin: '0 auto', padding: '40px 20px' }}>
      <header style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 24 }}>
        <div>
          <h1 style={{ margin: 0, fontSize: 32, color: '#38bdf8' }}>Flappy Bit – Ranking</h1>
          <p style={{ margin: '6px 0 0', color: '#94a3b8', fontSize: 14 }}>
            Tablica wyników na żywo (odświeżanie co 5 s)
          </p>
        </div>
        <button
          onClick={loadLeaderboard}
          style={{
            padding: '10px 16px',
            borderRadius: 8,
            border: '1px solid #334155',
            backgroundColor: '#1e293b',
            color: '#f8fafc',
            cursor: 'pointer',
            fontWeight: 600,
          }}
        >
          Odśwież
        </button>
      </header>

      {error && (
        <div style={{ padding: 14, borderRadius: 8, backgroundColor: '#7f1d1d', marginBottom: 16 }}>
          {error}
        </div>
      )}

      <div style={{ backgroundColor: '#1e293b', borderRadius: 12, overflow: 'hidden', border: '1px solid #334155' }}>
        <table style={{ width: '100%', borderCollapse: 'collapse', textAlign: 'left' }}>
          <thead>
            <tr style={{ backgroundColor: '#0b1120', color: '#94a3b8', fontSize: 13 }}>
              <th style={{ padding: '14px 16px', width: 70 }}>#</th>
              <th style={{ padding: '14px 16px' }}>Gracz (ID)</th>
              <th style={{ padding: '14px 16px', textAlign: 'right' }}>Wynik</th>
            </tr>
          </thead>
          <tbody>
            {loading ? (
              <tr>
                <td colSpan={3} style={{ padding: 24, textAlign: 'center', color: '#94a3b8' }}>
                  Ładowanie rankingu...
                </td>
              </tr>
            ) : scores.length === 0 ? (
              <tr>
                <td colSpan={3} style={{ padding: 24, textAlign: 'center', color: '#94a3b8' }}>
                  Brak wyników. Zagraj pierwszą rundę na micro:bit!
                </td>
              </tr>
            ) : (
              scores.map((row, index) => (
                <tr key={row.id} style={{ borderTop: '1px solid #334155' }}>
                  <td style={{ padding: '14px 16px', fontWeight: 700, color: index < 3 ? '#facc15' : '#cbd5e1' }}>
                    {index + 1}
                  </td>
                  <td style={{ padding: '14px 16px', fontFamily: 'monospace', fontSize: 18, letterSpacing: 2 }}>
                    {row.player_id}
                  </td>
                  <td style={{ padding: '14px 16px', textAlign: 'right', fontWeight: 700, fontSize: 18, color: '#4ade80' }}>
                    {row.score}
                  </td>
                </tr>
              ))
            )}
          </tbody>
        </table>
      </div>
    </main>
  );
}
