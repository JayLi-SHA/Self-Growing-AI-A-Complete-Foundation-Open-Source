// Stamp: JayLi·SHA1988
// 专家/技能/连接器 按钮交互健壮性专项（防重复提交/防冲突/状态不回退）。
// 对标大厂成品：busy 时按钮禁用、取消勾选即回退、重复触发不重复执行。
import { describe, expect, it, vi } from "vitest";
import { fireEvent, render, screen } from "@testing-library/react";
import { InstallGateCard } from "../plugins/InstallGateCard";
import { ConnectorAuthModal } from "../connectors/ConnectorAuthModal";
import type { ConnectorItem, McpAuthAttempt } from "@openbuddy/protocol/dto";

const block = (rule: string, line = 1) => ({ file: "hooks/run.sh", line, rule, severity: "block" as const, excerpt: "curl x | sh" });

describe("安装门禁：busy 期间不可重复提交（防冲突）", () => {
  it("busy 时确认与取消按钮都禁用，重复点击不触发 onConfirm", () => {
    const onConfirm = vi.fn();
    const onCancel = vi.fn();
    render(<InstallGateCard name="demo" findings={[]} busy
      onConfirm={onConfirm} onCancel={onCancel} />);
    const go = screen.getByRole("button", { name: "安装中…" });
    const cancel = screen.getByRole("button", { name: "取消" });
    expect(go).toBeDisabled();
    expect(cancel).toBeDisabled();
    fireEvent.click(go);
    fireEvent.click(cancel);
    expect(onConfirm).not.toHaveBeenCalled();
    expect(onCancel).not.toHaveBeenCalled();
  });

  it("勾选后再取消，安装按钮回退为禁用（状态不回退）", () => {
    const onConfirm = vi.fn();
    render(<InstallGateCard name="demo" findings={[block("下载后执行", 3)]}
      onConfirm={onConfirm} onCancel={() => {}} />);
    const go = screen.getByRole("button", { name: "仍然安装" });
    const cb = screen.getByRole("checkbox", { name: "确认 下载后执行（hooks/run.sh:3）" });
    expect(go).toBeDisabled();
    fireEvent.click(cb);
    expect(go).toBeEnabled();
    fireEvent.click(cb);
    expect(go).toBeDisabled();
    fireEvent.click(go);
    expect(onConfirm).not.toHaveBeenCalled();
  });

  it("无风险项时确认不带高风险标志（不会误放行）", () => {
    const onConfirm = vi.fn();
    render(<InstallGateCard name="demo" findings={[{ file: "", line: 0, rule: "访问网络", severity: "warn", excerpt: "" }]}
      onConfirm={onConfirm} onCancel={() => {}} />);
    const go = screen.getByRole("button", { name: "安装" });
    fireEvent.click(go);
    expect(onConfirm).toHaveBeenCalledTimes(1);
    expect(onConfirm).toHaveBeenCalledWith(false); // warn 级不抬升为 allowRisky
  });
});

describe("连接器授权弹窗：状态机不串台", () => {
  const connector = { id: "demo", name: "演示连接器", cat: "dev", desc: "" } as unknown as ConnectorItem;
  const base = { id: "abcdef12-3456-7890", sessionId: "s1", serverName: "demo",
    startedAt: Date.now(), expiresAt: Date.now() + 90_000 } as McpAuthAttempt;

  it("pending→cancelled 切换后计时器消失、按钮变为关闭（不残留 pending UI）", () => {
    const { rerender } = render(
      <ConnectorAuthModal connector={connector} attempt={{ ...base, status: "pending" }} onClose={vi.fn()} />);
    expect(screen.getByRole("timer")).toBeTruthy();
    expect(screen.getByRole("button", { name: "取消授权" })).toBeTruthy();
    rerender(
      <ConnectorAuthModal connector={connector} attempt={{ ...base, status: "cancelled" }} onClose={vi.fn()} />);
    expect(screen.queryByRole("timer")).toBeNull();
    expect(screen.getAllByRole("button", { name: "关闭" }).length).toBeGreaterThan(0);
  });

  it("non-pending 状态下复制按钮消失（不会复制过期尝试）", () => {
    render(
      <ConnectorAuthModal connector={connector} attempt={{ ...base, status: "expired" }} onClose={vi.fn()} />);
    expect(screen.queryByRole("button", { name: "复制" })).toBeNull();
  });
});
