import { Button } from "./components/ui/button"

function App() {
  return (
    <div className="flex flex-col items-center justify-center min-h-screen bg-background text-foreground gap-4">
      <h1 className="text-4xl font-bold">SubTrackr Dashboard</h1>
      <p className="text-muted-foreground">Tailwind și Shadcn funcționează perfect!</p>
      <Button>Primul meu buton Shadcn</Button>
    </div>
  )
}

export default App