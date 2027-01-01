import { NextRequest, NextResponse } from "next/server";

const issuer = process.env.OIDC_ISSUER ?? "http://127.0.0.1:8080/realms/fde";
const casesUrl = process.env.CASES_URL ?? "http://127.0.0.1:8094/cases";

export async function GET(request: NextRequest) {
  const header = request.headers.get("authorization") ?? "";
  const token = header.startsWith("Bearer ") ? header.slice(7) : "";
  if (!token) {
    return NextResponse.json({ error: "token" }, { status: 401 });
  }
  const userinfo = await fetch(`${issuer}/protocol/openid-connect/userinfo`, {
    headers: { Authorization: `Bearer ${token}` },
  });
  if (!userinfo.ok) {
    return NextResponse.json({ error: "token" }, { status: 401 });
  }
  const claims = (await userinfo.json()) as { tenant?: string };
  if (!claims.tenant) {
    return NextResponse.json({ error: "tenant" }, { status: 401 });
  }
  const upstream = await fetch(`${casesUrl}?tenant=${encodeURIComponent(claims.tenant)}`);
  const body = await upstream.json();
  return NextResponse.json({ tenant: claims.tenant, cases: body });
}
