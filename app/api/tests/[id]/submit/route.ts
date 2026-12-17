import { NextResponse } from "next/server";
import { isSignedIn } from "@/lib/auth";
import { submitTest } from "@/lib/tests";

export async function POST(_: Request, ctx: { params: Promise<{ id: string }> }) {
  if (!(await isSignedIn())) return NextResponse.json({ error: "Signed out" }, { status: 401 });
  const { id } = await ctx.params;
  await submitTest(id);
  return NextResponse.json({ ok: true });
}
