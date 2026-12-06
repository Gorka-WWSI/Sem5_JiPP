export const metadata = {
  title: 'Flappy Bit – Tablica liderów',
  description: 'Ranking na żywo z konsoli BBC micro:bit',
};

export default function RootLayout({ children }) {
  return (
    <html lang="pl">
      <body
        style={{
          margin: 0,
          minHeight: '100vh',
          backgroundColor: '#0f172a',
          color: '#f8fafc',
          fontFamily: 'system-ui, -apple-system, sans-serif',
        }}
      >
        {children}
      </body>
    </html>
  );
}
