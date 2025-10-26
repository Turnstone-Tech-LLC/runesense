# RuneSense Frontend

SvelteKit frontend for viewing AI interaction logs and daily summaries.

## Features

- **Today's Summary:** AI-powered summary of your daily AI interactions
- **Log Timeline:** Chronological view of all captured interactions
- **Real-time Updates:** Refresh to see new entries
- **Clean UI:** Minimal, responsive design with Tailwind CSS

## Tech Stack

- **SvelteKit:** Modern frontend framework
- **TypeScript:** Type-safe development
- **Tailwind CSS:** Utility-first styling
- **Vite:** Fast build tool

## Setup

### Prerequisites
- Node.js 18+
- Running backend (see [../backend/README.md](../backend/README.md))

### Installation

1. **Install dependencies:**
   ```bash
   npm install
   ```

2. **Configure API URL (optional):**

   By default, the frontend connects to `http://localhost:8000`.

   To change this, create a `.env` file:
   ```bash
   VITE_API_BASE_URL=http://your-backend-url:8000
   ```

### Running the Development Server

```bash
npm run dev
```

The app will be available at `http://localhost:5173`.

To automatically open in your browser:
```bash
npm run dev -- --open
```

### Building for Production

```bash
npm run build
```

Preview the production build:
```bash
npm run preview
```

## Project Structure

```
apps/frontend/
├── src/
│   ├── routes/
│   │   ├── +layout.svelte    # Root layout (imports CSS)
│   │   └── +page.svelte       # Home page
│   ├── lib/
│   │   ├── api.ts             # API client functions
│   │   └── config.ts          # Configuration
│   └── app.css                # Tailwind directives
├── static/                    # Static assets
├── package.json
├── svelte.config.js
├── tailwind.config.js         # Tailwind configuration
└── vite.config.ts             # Vite configuration
```

## API Integration

The frontend connects to the backend API at `http://localhost:8000` by default.

### Endpoints Used:
- `GET /api/logs` - Fetch log entries
- `GET /api/summary/today` - Fetch today's summary
- `GET /health` - Health check

See [src/lib/api.ts](src/lib/api.ts) for implementation details.

## Development

### Adding New Pages

Create a new file in `src/routes/`:
```bash
src/routes/stats/+page.svelte    # Creates /stats route
```

### Adding Components

Create components in `src/lib/components/`:
```typescript
// src/lib/components/LogEntry.svelte
<script lang="ts">
  export let log: LogEntry;
</script>

<div class="log-entry">
  <!-- Component HTML -->
</div>
```

### Styling

Tailwind CSS is configured. Use utility classes:
```html
<div class="bg-white rounded-lg shadow p-6">
  <h2 class="text-xl font-semibold">Title</h2>
</div>
```

Custom styles can be added to `src/app.css`.

## Troubleshooting

### Backend Connection Error
```
Failed to fetch logs: Failed to fetch
```

**Solution:** Ensure the backend is running on `http://localhost:8000`:
```bash
cd ../backend
uvicorn main:app --reload
```

### CORS Error
```
Access to fetch blocked by CORS policy
```

**Solution:** Check `ALLOWED_ORIGINS` in backend `.env` file includes `http://localhost:5173`.

### Tailwind Styles Not Working
```bash
# Rebuild the frontend
npm run dev
```

Ensure `app.css` is imported in `+layout.svelte`.

## License

MIT License - see [LICENSE](../../LICENSE) for details.
