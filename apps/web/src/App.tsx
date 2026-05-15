import { useState } from "react";
import { Sparkles } from "lucide-react";
import { Button } from "@/components/ui/button";

export function App() {
  const [count, setCount] = useState(0);

  return (
    <main className="min-h-screen flex items-center justify-center bg-background text-foreground">
      <div className="flex flex-col items-center gap-6 p-8">
        <div className="flex items-center gap-2">
          <Sparkles className="size-6" />
          <h1 className="text-3xl font-semibold tracking-tight">Tissue</h1>
        </div>
        <p className="text-muted-foreground">
          Vite + React + Tailwind v4 + shadcn/ui
        </p>
        <Button onClick={() => setCount((c) => c + 1)}>
          Clicked {count} times
        </Button>
      </div>
    </main>
  );
}
