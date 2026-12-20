// Embed fonts for offline use. npm run build with Vite emits a single CSS and JS asset.
import { defineConfig } from 'vite'
export default defineConfig({build:{assetsInlineLimit: 150000, modulePreload:false}})
