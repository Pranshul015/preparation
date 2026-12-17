import { redirect } from "next/navigation";
import { isSignedIn } from "@/lib/auth";
import LoginForm from "./LoginForm";

export default async function LoginPage() {
  if (await isSignedIn()) redirect("/");
  return (
    <main className="login">
      <h1>CET 2027 Mock Tests</h1>
      <LoginForm />
    </main>
  );
}
