import { neon } from '@neondatabase/serverless';

export const dynamic = 'force-dynamic';

export async function POST(request) {
  try {
    const apiKey = request.headers.get('x-api-key');
    if (process.env.API_KEY && apiKey !== process.env.API_KEY) {
      return Response.json({ error: 'Unauthorized' }, { status: 401 });
    }

    const body = await request.json();
    const rawPlayer = typeof body.player_id === 'string' ? body.player_id.trim().toUpperCase() : '';
    const score = Number(body.score);
    const packetId = body.packet_id ? String(body.packet_id).slice(0, 16) : null;

    if (!rawPlayer || rawPlayer.length > 16) {
      return Response.json({ error: 'Invalid player_id' }, { status: 400 });
    }
    if (!Number.isInteger(score) || score < 0) {
      return Response.json({ error: 'Invalid score' }, { status: 400 });
    }

    const sql = neon(process.env.DATABASE_URL);
    const rows = await sql`
      INSERT INTO scores (player_id, score, packet_id)
      VALUES (${rawPlayer}, ${score}, ${packetId})
      RETURNING id, player_id, score, created_at
    `;

    return Response.json({ ok: true, entry: rows[0] }, { status: 201 });
  } catch (err) {
    console.error('POST /api/scores error:', err);
    return Response.json({ error: 'Server error' }, { status: 500 });
  }
}
