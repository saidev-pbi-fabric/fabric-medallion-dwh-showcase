// Register the app data schema. Run npm run build from the app root to compile it.
import { Decision } from './Decision.js';
export type { UniversalAppSchema } from '@rayfin-app/shared';
export { Decision };
export const schema = [Decision];
