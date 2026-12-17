import "server-only";
import { createHmac, timingSafeEqual } from "node:crypto";
import { cookies } from "next/headers";
import { redirect } from "next/navigation";

const COOKIE = "cet_session";

function sign(value: string) {
  const secret = process.env.SESSION_SECRET || process.env.APP_PASSWORD || "";
  return createHmac("sha256", secret).update(value).digest("hex");
}

export function passwordOk(input: string) {
  const want = process.env.APP_PASSWORD || "";
  if (!want) return false;
  const a = Buffer.from(sign("pw:" + input));
  const b = Buffer.from(sign("pw:" + want));
  return a.length === b.length && timingSafeEqual(a, b);
}

export async function startSession() {
  const issued = Date.now().toString();
  (await cookies()).set(COOKIE, issued + "." + sign(issued), {
    httpOnly: true,
    sameSite: "lax",
    secure: process.env.NODE_ENV === "production",
    path: "/",
    maxAge: 60 * 60 * 24 * 90,
  });
}

export async function endSession() {
  (await cookies()).delete(COOKIE);
}

export async function isSignedIn() {
  const v = (await cookies()).get(COOKIE)?.value;
  if (!v) return false;
  const [issued, mac] = v.split(".");
  if (!issued || !mac) return false;
  const want = sign(issued);
  return mac.length === want.length && timingSafeEqual(Buffer.from(mac), Buffer.from(want));
}

export async function requireSignIn() {
  if (!(await isSignedIn())) redirect("/login");
}
