import './globals.css'
export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html>
      <body style={{ fontFamily: 'Inter, sans-serif', background: '#0b1020', color: '#e5e7eb' }}>{children}</body>
    </html>
  );
}
