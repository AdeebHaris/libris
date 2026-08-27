export default {
  '/api/openlibrary': {
    target: 'https://openlibrary.org',
    secure: true,
    changeOrigin: true,
    rewrite: (path) => path.replace(/^\/api\/openlibrary/, ''),
    configure: (proxy) => {
      proxy.on('error', (err) => console.error('[proxy error]', err));
    }
  },
  '/api/covers': {
    target: 'https://covers.openlibrary.org',
    secure: true,
    changeOrigin: true,
    rewrite: (path) => path.replace(/^\/api\/covers/, ''),
  }
};
