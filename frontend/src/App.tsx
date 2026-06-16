import { useState, useEffect } from 'react';

export default function App() {
  const [query, setQuery] = useState('');
  const [output, setOutput] = useState('');
  const [loading, setLoading] = useState(false);
  const [darkMode, setDarkMode] = useState(true);
  const [sidebarOpen, setSidebarOpen] = useState(true);
  const [messages, setMessages] = useState<Array<{role: string, content: string}>>([]);

  async function submit(e: React.FormEvent) {
    e.preventDefault();
    setLoading(true);
    setOutput('');
    try {
      const res = await fetch('http://localhost:8000/chat/send', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ message: query, model: 'local' }),
      });
      const data = await res.json();
      setOutput(data.response);
    } catch {
      setOutput('offline mode (frontend only)');
    } finally {
      setLoading(false);
    }
  }

  return (
    <div className="h-screen w-screen flex">
      <aside className="w-64 border-r border-white/10 bg-[#050505] flex flex-col">
        <div className="p-4 flex items-center gap-3">
          <div className="h-10 w-10 rounded-2xl bg-gradient-to-br from-yellow-400 to-amber-500 flex items-center justify-center text-black font-bold text-lg shadow-lg shadow-yellow-500/20">RAA</div>
          <div>
            <div className="text-sm font-semibold leading-tight">RAA Workspace</div>
            <div className="text-xs text-white/60">The Ascended AI</div>
          </div>
        </div>
        <nav className="px-3 text-sm text-white/80 space-y-1">
          <a href="#" className="block rounded-xl bg-white/10 px-3 py-2">Chat</a>
          <a href="#" className="block rounded-xl px-3 py-2 hover:bg-white/5">Research</a>
          <a href="#" className="block rounded-xl px-3 py-2 hover:bg-white/5">Memory</a>
          <a href="#" className="block rounded-xl px-3 py-2 hover:bg-white/5">Workflows</a>
        </nav>
      </aside>
      <main className="flex-1 flex flex-col">
        <header className="h-14 border-b border-white/10 flex items-center justify-between px-5">
          <div className="text-sm font-medium flex items-center gap-2">☀ RAA Workspace</div>
          <div className="text-xs text-white/60">Press / to command</div>
        </header>
        <section className="flex-1 overflow-auto p-6 space-y-4">
          <div className="rounded-2xl border border-white/10 bg-[#111] p-4">
            <p className="text-white/80">How can I illuminate your day?</p>
          </div>
          {output && (
            <div className="rounded-2xl border border-yellow-400/30 bg-[#111] p-4 whitespace-pre-wrap">{output}</div>
          )}
        </section>
        <form onSubmit={submit} className="p-4 border-t border-white/10">
          <div className="flex gap-3">
            <input
              value={query}
              onChange={(e) => setQuery(e.target.value)}
              placeholder="Message RAA... (Press / to focus)"
              className="flex-1 rounded-2xl bg-[#111] border border-white/10 px-4 py-3 text-sm placeholder:text-white/40 focus:outline-none focus:border-yellow-400/50"
            />
            <button
              type="submit"
              disabled={loading}
              className="rounded-2xl bg-yellow-400 px-4 py-2 text-sm font-semibold text-black hover:bg-yellow-300 disabled:opacity-60"
            >
              {loading ? '...' : 'Send'}
            </button>
          </div>
        </form>
      </main>
    </div>
  );
}
