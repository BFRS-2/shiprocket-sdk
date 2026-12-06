// @hey-api/openapi-ts (pinned in package.json). Input is the derived file from scripts/normalize-spec.mjs.
// Output is generated code: never edit src/generated/ by hand; change the spec or this config and regenerate.
export default {
  input: '../build/typescript.openapi.json',
  output: { path: 'src/generated' },
  plugins: ['@hey-api/client-fetch', '@hey-api/typescript', { name: '@hey-api/sdk' }],
};
