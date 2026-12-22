import { afterEach, expect, it, vi } from 'vitest';
import { research } from '../src/commands/research.js';
import { streamSse } from '../src/http.js';
import { EXIT } from '../src/errors.js';

vi.mock('../src/config.js', () => ({
  loadConfig: () => ({ apiKey: 'test-only', base: 'https://example.invalid' }),
}));
vi.mock('../src/http.js', () => ({ streamSse: vi.fn() }));

afterEach(() => vi.restoreAllMocks());

it('keeps the conversation reference without recommending another paid submission', async () => {
  const errors = vi.spyOn(console, 'error').mockImplementation(() => {});
  vi.mocked(streamSse).mockImplementation(async function* () { return; });
  expect(await research('example', { conversationId: 'original', quiet: true })).toBe(EXIT.ERROR);
  expect(streamSse).toHaveBeenCalledTimes(1);
  const message = errors.mock.calls.flat().join(' ');
  expect(message).toContain('conversation_id=original');
  expect(message).toContain('不要重新提交');
  expect(message).not.toContain('cue research');
  expect(message).not.toContain('--timeout');
});
