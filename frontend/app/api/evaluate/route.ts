import { NextRequest, NextResponse } from 'next/server';

export async function POST(req: NextRequest) {
  const body = await req.json();
  const apiBase = process.env.NEXT_PUBLIC_API_BASE || 'http://api:8000';

  const res = await fetch(`${apiBase}/triggers/evaluate`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(body),
    cache: 'no-store',
  });

  if (!res.ok) {
    return NextResponse.json({ error: 'Failed to evaluate trigger' }, { status: 500 });
  }

  const data = await res.json();
  return NextResponse.json(data);
}
