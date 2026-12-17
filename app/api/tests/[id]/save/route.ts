import { NextResponse } from "next/server";
import { isSignedIn } from "@/lib/auth";
import { saveItems, type SaveItem } from "@/lib/tests";

export async function POST(req: Request, ctx: { params: Promise<{ id: string }> }) {
  if (!(await isSignedIn())) return NextResponse.json({ error: "Signed out" }, { status: 401 });
  const { id } = await ctx.params;
  const body = (await req.json().catch(() => null)) as { items?: SaveItem[] } | null;
  if (!body?.items || !Array.isArray(body.items) || body.items.length > 200) return NextResponse.json({ error: "Bad request" }, { status: 400 });
  try {
    await saveItems(id, body.items);
    return NextResponse.json({ ok: true });
  } catch (e) {
    return NextResponse.json({ error: e instanceof Error ? e.message : "Save failed" }, { status: 409 });
  }
}
