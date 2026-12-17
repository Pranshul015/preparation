import Link from "next/link";
import { logout } from "@/app/actions";

export default function TopNav() {
  return (
    <header className="topnav">
      <Link href="/" className="brand">CET 2027 Mocks</Link>
      <nav>
        <Link href="/">Tests</Link>
        <Link href="/history">Results</Link>
        <Link href="/import">Add questions</Link>
        <form action={logout}><button className="link">Sign out</button></form>
      </nav>
    </header>
  );
}
