// Stamp: JayLi·SHA1988
// 落款: JayLi（李嘉·SHA1988） ｜ 钢印: JayLi·SHA1988 ｜ Apache-2.0
/**
 * 全新安装时预置「他·本体」provider/model，指向本体桥接 127.0.0.1:11436/v1。
 *
 * 这是壳的功能层接线（工具怎么用），不是本体的行为规则：
 * - 回环地址免 Key（isKeylessProvider），所以 auth.ready=true，首屏不再卡在"请先配置 API Key"。
 * - 只在 catalog 完全为空（首次安装）时写入；用户已有任何 provider 就绝不覆盖。
 * - 端口可用 HIM_BRIDGE_PORT 覆盖，与 him_bridge.py / start-him.bat 保持一致。
 * - 本体 him_v10.py 一行不改；元格肌肉可拔插，这只是默认接线。
 */
// modelKey 的格式为 `model:<encodeURIComponent(provider)>/<encodeURIComponent(modelId)>`；
// 这里 id 均为安全 ASCII，直接拼接即可，避免 desktop main 跨层 import services 深层模块。
const himModelKey = `model:${encodeURIComponent('him-local')}/${encodeURIComponent('him')}`;

export const HIM_PROVIDER_ID = 'him-local';
export const HIM_MODEL_ID = 'him';

/** engine.handlers 的最小形状，便于独立单测注入假对象。 */
export interface SeedHandlers {
  providers_list: () => { providers?: unknown[]; models?: unknown[] } | Promise<{ providers?: unknown[]; models?: unknown[] }>;
  providers_save_provider: (p: Record<string, unknown>) => unknown | Promise<unknown>;
  providers_save_model: (p: Record<string, unknown>) => unknown | Promise<unknown>;
  agents_defaults_get: () => { defaultModel?: string; invalidDefault?: boolean } | Promise<{ defaultModel?: string; invalidDefault?: boolean }>;
  agents_defaults_save: (p: Record<string, unknown>) => unknown | Promise<unknown>;
}

function bridgeBaseUrl(): string {
  const port = Number(process.env.HIM_BRIDGE_PORT) || 11436;
  return `http://127.0.0.1:${port}/v1`;
}

/**
 * 若 provider catalog 为空，写入 him-local/him 并设为默认。
 * 返回是否实际写入（供日志/测试断言）。
 */
export async function seedBodyBridgeProvider(handlers: SeedHandlers): Promise<boolean> {
  const list = await handlers.providers_list();
  if ((list?.providers?.length ?? 0) > 0 || (list?.models?.length ?? 0) > 0) {
    return false; // 用户已有配置，绝不覆盖
  }
  await handlers.providers_save_provider({
    id: HIM_PROVIDER_ID,
    provider: {
      id: HIM_PROVIDER_ID,
      providerKind: 'him',
      label: '他·本体（him-local）',
      baseUrl: bridgeBaseUrl(),
      apiBackend: 'chat_completions',
      authScheme: 'bearer',
      contextWindow: 8192,
    },
  });
  await handlers.providers_save_model({
    providerId: HIM_PROVIDER_ID,
    model: {
      providerId: HIM_PROVIDER_ID,
      modelId: HIM_MODEL_ID,
      name: '他 Him（本体 · 可拔插元格肌肉）',
      contextWindow: 8192,
      reasoning: false,
      input: ['text'],
    },
  });
  await handlers.agents_defaults_save({
    defaults: {
      defaultModel: himModelKey,
      defaultProviderId: HIM_PROVIDER_ID,
      defaultPermission: 'ask',
      rememberToolApprovals: false,
    },
  });
  return true;
}
