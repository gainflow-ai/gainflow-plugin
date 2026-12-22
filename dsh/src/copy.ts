/** What the Plugins page says about the Gainflow account. */
import type { McpAccountCopy } from "@deepseek-ai/dsh-mcp-account";

export const ACCOUNT_COPY: McpAccountCopy = {
  title: { en: "Gainflow account", zh: "Gainflow 账号" },
  connect: { en: "Connect Gainflow", zh: "连接 Gainflow" },
  activation: {
    title: { en: "Connect your Gainflow account", zh: "连接 Gainflow 账号" },
    body: {
      en: "The Gainflow plugin is on. Sign in to use it in conversations. New accounts get 1,000 free credits every month.",
      zh: "Gainflow 插件已开启。登录后即可在对话中使用。新账号每月有 1,000 免费额度。",
    },
  },
  detail: {
    disconnected: {
      en: "Sign in to read web pages, watch them for changes and look up brands from a conversation.",
      zh: "登录后，可以在对话中读取网页、监控网页变化、查询品牌信息。",
    },
    waitingBrowser: {
      en: "The Gainflow sign-in page is open. Finish there, then come back here to see the result.",
      zh: "已打开 Gainflow 登录页面。完成登录后，回到这里查看结果。",
    },
    authorizing: { en: "Finishing sign-in with Gainflow.", zh: "正在完成 Gainflow 登录。" },
    connecting: { en: "Connecting to Gainflow.", zh: "正在连接 Gainflow。" },
    connected: { en: "Ask the agent to use Gainflow in a conversation.", zh: "可以在对话中直接请 Agent 使用 Gainflow。" },
    rejected: {
      en: "Gainflow no longer accepts this sign-in. Connect again.",
      zh: "Gainflow 不再接受当前授权，请重新连接。",
    },
    scope: {
      en: "This sign-in lacks a permission Gainflow needs. Connect again and confirm it.",
      zh: "当前授权缺少所需权限。请重新连接并确认权限。",
    },
  },
  signOut: {
    title: { en: "Sign out of Gainflow?", zh: "退出 Gainflow 登录？" },
    body: {
      en: "This deletes the Gainflow sign-in saved in DSH. Monitors you created keep running in your Gainflow account.",
      zh: "将删除 DSH 保存的 Gainflow 授权。你创建的监控会继续在 Gainflow 账号中运行。",
    },
  },
  notice: {
    connected: { en: "Gainflow is connected.", zh: "已连接 Gainflow。" },
    signedOut: { en: "Signed out of Gainflow.", zh: "已退出 Gainflow 登录。" },
  },
};
