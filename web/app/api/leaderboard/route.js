import { neon } from '@neondatabase/serverless';

export const dynamic = 'force-dynamic';

export async function GET(request) {
  try {
    const { searchParams } = new URL(request.url);
    const format = searchParams.get('format');
    const defaultLimit = format === 'plain' ? 3 : 10;
    const rawLimit = parseInt(searchParams.get('limit') || String(defaultLimit), 10);
    const limit = Math.min(Math.max(Number.isNaN(rawLimit) ? defaultLimit : rawLimit, 1), 50);

    const sql = neon(process.env.DATABASE_URL);
    const rows = await sql`
      SELECT id, player_id, score, created_at
      FROM scores
      ORDER BY score DESC, created_at ASC
      LIMIT ${limit}
    `;

    if (format === 'plain') {
      const text = rows.length
        ? rows.map((r, i) => `${i + 1}.${r.player_id} ${r.score}`).join('\n')
        : 'Brak wynikow';
      return new Response(text, {
        status: 200,
        headers: { 'Content-Type': 'text/plain; charset=utf-8' },
      });
    }

    return Response.json({ leaderboard: rows });
  } catch (err) {
    console.error('GET /api/leaderboard error:', err);
    return Response.json({ error: 'Server error' }, { status: 500 });
  }
}
