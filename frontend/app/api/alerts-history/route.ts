import { NextResponse } from 'next/server';

export async function GET() {
  const apiBase = process.env.NEXT_PUBLIC_API_BASE || 'http://api:8000';
  const res = await fetch(`${apiBase}/alerts/history?limit=100`, { cache: 'no-store' });
  const data = await res.json();
  return NextResponse.json(data, { status: res.status });
}
