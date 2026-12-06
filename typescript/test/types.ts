// Compile-time checks only (run by `npm run typecheck`).
import { Shiprocket } from '../src/index';

export async function typeChecks(sr: Shiprocket) {
  const countries = await sr.listCountries();
  const first: number | undefined = countries.data?.[0]?.id;
  // @ts-expect-error getOrder requires its path parameter
  await sr.getOrder();
  await sr.getOrder({ path: { id: 1 } });
  return first;
}
