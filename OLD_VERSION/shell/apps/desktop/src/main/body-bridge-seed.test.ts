// Stamp: JayLi·SHA1988
// @vitest-environment node
import { afterEach, describe, expect, it } from "vitest";
import { HIM_MODEL_ID, HIM_PROVIDER_ID, seedBodyBridgeProvider, type SeedHandlers } from "./body-bridge-seed.js";

const savedPort = process.env.HIM_BRIDGE_PORT;
afterEach(() => {
  if (savedPort === undefined) delete process.env.HIM_BRIDGE_PORT;
  else process.env.HIM_BRIDGE_PORT = savedPort;
});

function fakeHandlers(opts: { providers?: unknown[]; models?: unknown[] } = {}): SeedHandlers & {
  savedProvider: Record<string, unknown>[]; savedModel: Record<string, unknown>[]; savedDefaults: Record<string, unknown>[];
} {
  const savedProvider: Record<string, unknown>[] = [];
  const savedModel: Record<string, unknown>[] = [];
  const savedDefaults: Record<string, unknown>[] = [];
  return {
    savedProvider, savedModel, savedDefaults,
    providers_list: async () => ({ providers: opts.providers ?? [], models: opts.models ?? [] }),
    providers_save_provider: async (p) => { savedProvider.push(p as Record<string, unknown>); },
    providers_save_model: async (p) => { savedModel.push(p as Record<string, unknown>); },
    agents_defaults_get: async () => ({}),
    agents_defaults_save: async (p) => { savedDefaults.push(p as Record<string, unknown>); },
  };
}

describe("seedBodyBridgeProvider — 全新安装预置本体桥接", () => {
  it("catalog 为空时写入 him-local/him 并设为默认，端点为 127.0.0.1:11436/v1", async () => {
    const h = fakeHandlers();
    const seeded = await seedBodyBridgeProvider(h);
    expect(seeded).toBe(true);
    expect(h.savedProvider).toHaveLength(1);
    const provider = (h.savedProvider[0].provider ?? {}) as Record<string, unknown>;
    expect(provider.id).toBe(HIM_PROVIDER_ID);
    expect(provider.baseUrl).toBe("http://127.0.0.1:11436/v1");
    expect(provider.providerKind).toBe("him");
    const model = (h.savedModel[0].model ?? {}) as Record<string, unknown>;
    expect(model.providerId).toBe(HIM_PROVIDER_ID);
    expect(model.modelId).toBe(HIM_MODEL_ID);
    expect((h.savedDefaults[0].defaults as Record<string, unknown>).defaultModel).toContain(HIM_PROVIDER_ID);
  });

  it("用户已有任何 provider 时绝不覆盖（保留自主配置）", async () => {
    const h = fakeHandlers({ providers: [{ id: "my-cloud" }] });
    const seeded = await seedBodyBridgeProvider(h);
    expect(seeded).toBe(false);
    expect(h.savedProvider).toHaveLength(0);
    expect(h.savedModel).toHaveLength(0);
    expect(h.savedDefaults).toHaveLength(0);
  });

  it("HIM_BRIDGE_PORT 覆盖端点端口（与桥接/启动器一致）", async () => {
    process.env.HIM_BRIDGE_PORT = "22436";
    const h = fakeHandlers();
    await seedBodyBridgeProvider(h);
    const provider = (h.savedProvider[0].provider ?? {}) as Record<string, unknown>;
    expect(provider.baseUrl).toBe("http://127.0.0.1:22436/v1");
  });
});
