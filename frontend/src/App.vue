<template>
  <el-config-provider :locale="zhCn">
    <el-container class="app-container">
      <el-header class="app-header">
        <div class="header-left" @click="router.push('/')">
          <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
            <path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z" />
          </svg>
          <span class="app-title">CyberWatch</span>
        </div>
        <div class="header-right">
          <button class="pro-toggle" @click="router.push('/pro')" title="CyberWatch Pro">
            <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
              <polygon points="13 2 3 14 12 14 11 22 21 10 12 10 13 2"/>
            </svg>
            <span>Pro</span>
          </button>
          <button class="theme-toggle" @click="toggleTheme" :title="theme === 'dark' ? '切换浅色' : '切换深色'">
            <svg v-if="theme === 'dark'" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
              <circle cx="12" cy="12" r="5" /><line x1="12" y1="1" x2="12" y2="3" /><line x1="12" y1="21" x2="12" y2="23" /><line x1="4.22" y1="4.22" x2="5.64" y2="5.64" /><line x1="18.36" y1="18.36" x2="19.78" y2="19.78" /><line x1="1" y1="12" x2="3" y2="12" /><line x1="21" y1="12" x2="23" y2="12" /><line x1="4.22" y1="19.78" x2="5.64" y2="18.36" /><line x1="18.36" y1="5.64" x2="19.78" y2="4.22" />
            </svg>
            <svg v-else width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
              <path d="M21 12.79A9 9 0 1111.21 3 7 7 0 0021 12.79z" />
            </svg>
          </button>
          <template v-if="user">
            <el-dropdown @command="handleCommand">
              <span class="user-btn">
                <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                  <path d="M20 21v-2a4 4 0 00-4-4H8a4 4 0 00-4 4v2" /><circle cx="12" cy="7" r="4" />
                </svg>
                {{ user.username }}
                <svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><polyline points="6 9 12 15 18 9" /></svg>
              </span>
              <template #dropdown>
                <el-dropdown-menu>
                  <el-dropdown-item command="user">个人中心</el-dropdown-item>
                  <el-dropdown-item command="admin">管理面板</el-dropdown-item>
                  <el-dropdown-item command="switch" divided>切换账号</el-dropdown-item>
                  <el-dropdown-item command="logout">退出登录</el-dropdown-item>
                </el-dropdown-menu>
              </template>
            </el-dropdown>
          </template>
          <template v-else>
            <el-button type="primary" size="small" class="login-btn" @click="router.push('/login')">
              登录
            </el-button>
          </template>
        </div>
      </el-header>
      <el-main class="app-main">
        <router-view v-slot="{ Component }">
          <transition name="page-fade" mode="out-in">
            <component :is="Component" />
          </transition>
        </router-view>
      </el-main>
    </el-container>
  </el-config-provider>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { ElConfigProvider } from 'element-plus'
import zhCn from 'element-plus/dist/locale/zh-cn.mjs'
import { useTheme } from '@/utils/theme'

const router = useRouter()
const user = ref(null)
const { theme, toggleTheme } = useTheme()

function loadUser() {
  const stored = localStorage.getItem('user')
  if (stored) {
    try { user.value = JSON.parse(stored) } catch { user.value = null }
  }
}

function handleCommand(cmd) {
  if (cmd === 'user') router.push('/user')
  else if (cmd === 'admin') router.push('/admin')
  else if (cmd === 'switch' || cmd === 'logout') {
    localStorage.removeItem('user')
    localStorage.removeItem('token')
    user.value = null
    router.push('/login')
  }
}

onMounted(loadUser)
window.addEventListener('storage', loadUser)
</script>

<style>
/* ════════════════════════════════════════════
   CSS 变量 ─ 深色主题 (默认)
   ════════════════════════════════════════════ */
:root,
[data-theme="dark"] {
  --bg-primary: #0a0f1d;
  --bg-secondary: #0d1225;
  --bg-card: rgba(19, 26, 48, 0.75);
  --bg-card-solid: #131a30;
  --bg-card-hover: rgba(26, 35, 64, 0.85);
  --bg-glass: rgba(19, 26, 48, 0.55);
  --bg-header: rgba(10, 15, 29, 0.72);
  --accent: #10b981;
  --accent-dim: rgba(16, 185, 129, 0.08);
  --accent-glow: rgba(16, 185, 129, 0.25);
  --blue: #06b6d4;
  --amber: #f59e0b;
  --text-primary: #e2e8f0;
  --text-secondary: #8892b0;
  --text-dim: #495670;
  --border: rgba(255, 255, 255, 0.06);
  --border-hover: rgba(16, 185, 129, 0.4);
  --shadow-card: 0 8px 32px rgba(0, 0, 0, 0.3);
  --shadow-glow: 0 0 40px rgba(16, 185, 129, 0.06);
  --gradient-bg: radial-gradient(ellipse 80% 50% at 50% -20%, rgba(16, 185, 129, 0.08), transparent), radial-gradient(ellipse 60% 40% at 80% 100%, rgba(6, 182, 212, 0.05), transparent);
  --gradient-accent: linear-gradient(135deg, #10b981, #06b6d4);
  --glass-blur: blur(20px) saturate(1.4);
}

/* ════════════════════════════════════════════
   CSS 变量 ─ 浅色主题
   ════════════════════════════════════════════ */
[data-theme="light"] {
  --bg-primary: #f0f4f8;
  --bg-secondary: #e8edf3;
  --bg-card: rgba(255, 255, 255, 0.7);
  --bg-card-solid: #ffffff;
  --bg-card-hover: rgba(255, 255, 255, 0.9);
  --bg-glass: rgba(255, 255, 255, 0.6);
  --bg-header: rgba(240, 244, 248, 0.78);
  --accent: #059669;
  --accent-dim: rgba(5, 150, 105, 0.08);
  --accent-glow: rgba(5, 150, 105, 0.2);
  --blue: #0891b2;
  --amber: #d97706;
  --text-primary: #1e293b;
  --text-secondary: #64748b;
  --text-dim: #94a3b8;
  --border: rgba(0, 0, 0, 0.08);
  --border-hover: rgba(5, 150, 105, 0.4);
  --shadow-card: 0 8px 32px rgba(0, 0, 0, 0.08);
  --shadow-glow: 0 0 40px rgba(5, 150, 105, 0.06);
  --gradient-bg: radial-gradient(ellipse 80% 50% at 50% -20%, rgba(5, 150, 105, 0.06), transparent), radial-gradient(ellipse 60% 40% at 80% 100%, rgba(8, 145, 178, 0.04), transparent);
  --gradient-accent: linear-gradient(135deg, #059669, #0891b2);
  --glass-blur: blur(20px) saturate(1.6);
}

/* ════════════════════════════════════════════
   全局基础样式
   ════════════════════════════════════════════ */
* { margin: 0; padding: 0; box-sizing: border-box; }
html, body, #app { height: 100%; }

body {
  background: var(--bg-primary);
  background-image: var(--gradient-bg);
  color: var(--text-primary);
  font-family: 'Inter', 'SF Pro Display', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
  -webkit-font-smoothing: antialiased;
  transition: background 0.4s ease, color 0.4s ease;
}

/* ════════════════════════════════════════════
   页面切换动画
   ════════════════════════════════════════════ */
.page-fade-enter-active,
.page-fade-leave-active {
  transition: opacity 0.25s ease, transform 0.25s ease;
}
.page-fade-enter-from {
  opacity: 0;
  transform: translateY(8px);
}
.page-fade-leave-to {
  opacity: 0;
  transform: translateY(-4px);
}

/* ════════════════════════════════════════════
   布局
   ════════════════════════════════════════════ */
.app-container {
  min-height: 100vh;
  background: transparent;
}

.app-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  background: var(--bg-header);
  backdrop-filter: var(--glass-blur);
  -webkit-backdrop-filter: var(--glass-blur);
  border-bottom: 1px solid var(--border);
  padding: 0 28px;
  height: 56px;
  position: sticky;
  top: 0;
  z-index: 200;
  transition: background 0.4s ease, border-color 0.4s ease;
}

.header-left {
  display: flex;
  align-items: center;
  gap: 10px;
  cursor: pointer;
  color: var(--accent);
}

.app-title {
  font-size: 18px;
  font-weight: 700;
  background: var(--gradient-accent);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
}

.header-right {
  display: flex;
  align-items: center;
  gap: 12px;
}

/* 主题切换按钮 */
.theme-toggle {
  display: flex;
  align-items: center;
  justify-content: center;
  width: 36px;
  height: 36px;
  border-radius: 10px;
  border: 1px solid var(--border);
  background: var(--bg-glass);
  backdrop-filter: blur(10px);
  color: var(--text-secondary);
  cursor: pointer;
  transition: all 0.3s cubic-bezier(0.25, 0.46, 0.45, 0.94);
}

.theme-toggle:hover {
  color: var(--accent);
  border-color: var(--accent);
  box-shadow: 0 0 16px var(--accent-dim);
  transform: scale(1.05);
}

.user-btn {
  display: flex;
  align-items: center;
  gap: 6px;
  color: var(--text-secondary);
  cursor: pointer;
  font-size: 14px;
  transition: color 0.3s;
}

.user-btn:hover { color: var(--text-primary); }

.login-btn {
  background: var(--gradient-accent) !important;
  border: none !important;
  border-radius: 8px !important;
  font-weight: 600 !important;
  box-shadow: 0 4px 15px var(--accent-glow);
  transition: all 0.3s ease !important;
}

.login-btn:hover {
  transform: translateY(-1px);
  box-shadow: 0 6px 20px var(--accent-glow) !important;
}

/* Pro 模式切换按钮 */
.pro-toggle {
  display: flex;
  align-items: center;
  gap: 6px;
  padding: 6px 14px;
  border-radius: 8px;
  border: 1px solid rgba(16, 185, 129, 0.3);
  background: rgba(16, 185, 129, 0.08);
  color: var(--accent);
  cursor: pointer;
  font-size: 12px;
  font-weight: 600;
  transition: all 0.3s;
  letter-spacing: 0.05em;
}
.pro-toggle:hover {
  background: rgba(16, 185, 129, 0.15);
  border-color: rgba(16, 185, 129, 0.5);
  box-shadow: 0 0 16px rgba(16, 185, 129, 0.15);
  transform: translateY(-1px);
}

.app-main {
  padding: 0 !important;
  min-height: calc(100vh - 56px);
  background: transparent;
}

/* ════════════════════════════════════════════
   Element Plus 深色覆写
   ════════════════════════════════════════════ */
[data-theme="dark"] .el-dropdown-menu {
  background: var(--bg-card-solid) !important;
  border: 1px solid var(--border) !important;
}

[data-theme="dark"] .el-dropdown-menu__item {
  color: var(--text-secondary) !important;
}

[data-theme="dark"] .el-dropdown-menu__item:hover {
  background: var(--accent-dim) !important;
  color: var(--accent) !important;
}

/* 日期选择器深色模式 */
[data-theme="dark"] .el-date-editor--daterange {
  --el-date-editor-width: 100%;
  background: rgba(255,255,255,0.04) !important;
  border: 1px solid var(--border) !important;
}
[data-theme="dark"] .el-date-editor .el-range-input {
  color: var(--text-primary) !important;
  background: transparent !important;
}
[data-theme="dark"] .el-date-editor .el-range-input::placeholder {
  color: var(--text-dim) !important;
}
[data-theme="dark"] .el-date-editor .el-range-separator {
  color: var(--text-dim) !important;
}
[data-theme="dark"] .el-date-editor .el-range__icon,
[data-theme="dark"] .el-date-editor .el-range__close-icon {
  color: var(--text-dim) !important;
}
[data-theme="dark"] .el-date-editor:hover {
  border-color: var(--accent) !important;
}

/* 日期弹出面板深色模式 */
[data-theme="dark"] .el-picker-panel {
  background: var(--bg-card-solid) !important;
  border: 1px solid var(--border) !important;
  box-shadow: 0 8px 32px rgba(0,0,0,0.4) !important;
}
[data-theme="dark"] .el-picker-panel__body {
  color: var(--text-primary) !important;
}
[data-theme="dark"] .el-date-range-picker__header {
  color: var(--text-primary) !important;
}
[data-theme="dark"] .el-date-table th {
  color: var(--text-dim) !important;
}
[data-theme="dark"] .el-date-table td {
  color: var(--text-secondary) !important;
}
[data-theme="dark"] .el-date-table td.today .el-date-table-cell__text {
  color: var(--accent) !important;
}
[data-theme="dark"] .el-date-table td.in-range .el-date-table-cell {
  background: var(--accent-dim) !important;
}
[data-theme="dark"] .el-date-table td.start-date .el-date-table-cell,
[data-theme="dark"] .el-date-table td.end-date .el-date-table-cell {
  background: var(--accent) !important;
}
[data-theme="dark"] .el-date-table td.start-date .el-date-table-cell__text,
[data-theme="dark"] .el-date-table td.end-date .el-date-table-cell__text {
  color: #fff !important;
}
[data-theme="dark"] .el-date-table td.available:hover {
  color: var(--accent) !important;
}
[data-theme="dark"] .el-date-table td.disabled {
  color: var(--text-dim) !important;
  opacity: 0.4;
}
[data-theme="dark"] .el-picker-panel__icon-btn {
  color: var(--text-secondary) !important;
}
[data-theme="dark"] .el-picker-panel__icon-btn:hover {
  color: var(--accent) !important;
}
[data-theme="dark"] .el-date-range-picker__content {
  border-color: var(--border) !important;
}

/* 弹窗深色模式 */
[data-theme="dark"] .el-dialog {
  background: var(--bg-card-solid) !important;
  border: 1px solid var(--border) !important;
}
[data-theme="dark"] .el-dialog__header {
  color: var(--text-primary) !important;
}
[data-theme="dark"] .el-dialog__title {
  color: var(--text-primary) !important;
}
[data-theme="dark"] .el-dialog__body {
  color: var(--text-secondary) !important;
}
[data-theme="dark"] .el-dialog__headerbtn .el-dialog__close {
  color: var(--text-dim) !important;
}
[data-theme="dark"] .el-dialog__headerbtn:hover .el-dialog__close {
  color: var(--text-primary) !important;
}
[data-theme="dark"] .el-overlay {
  background-color: rgba(0, 0, 0, 0.6) !important;
}

[data-theme="light"] .app-header {
  box-shadow: 0 2px 20px rgba(0, 0, 0, 0.06);
}

[data-theme="light"] .login-btn {
  box-shadow: 0 4px 15px rgba(5, 150, 105, 0.25);
}
</style>
