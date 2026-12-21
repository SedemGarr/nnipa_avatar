/** One dynamic import per piece of art. Written by scripts/build.js. */
export const loaders: Readonly<Record<string, () => Promise<{ default: string }>>>;
