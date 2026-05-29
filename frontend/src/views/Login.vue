<template>
  <div class="login-page">
    <!-- 动态背景 -->
    <div class="login-bg">
      <div class="bg-orb bg-orb-1"></div>
      <div class="bg-orb bg-orb-2"></div>
      <div class="bg-orb bg-orb-3"></div>
    </div>

    <div class="login-container">
      <!-- 左侧：平台介绍 -->
      <div class="login-left">
        <div class="login-left-content">
          <div class="login-brand">
            <svg width="48" height="48" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5">
              <path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z" />
            </svg>
            <h1>CyberWatch</h1>
            <p>网络安全资讯聚合平台</p>
          </div>

          <div class="feature-cards">
            <div class="feature-card">
              <div class="feature-icon" style="background: rgba(16,185,129,0.15); color: #10b981;">
                <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><polyline points="22 12 18 12 15 21 9 3 6 12 2 12"/></svg>
              </div>
              <div>
                <h4>实时采集</h4>
                <p>每 5 分钟自动抓取最新安全资讯</p>
              </div>
            </div>
            <div class="feature-card">
              <div class="feature-icon" style="background: rgba(6,182,212,0.15); color: #06b6d4;">
                <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M20.59 13.41l-7.17 7.17a2 2 0 01-2.83 0L2 12V2h10l8.59 8.59a2 2 0 010 2.82z"/><line x1="7" y1="7" x2="7.01" y2="7"/></svg>
              </div>
              <div>
                <h4>智能分类</h4>
                <p>AI 自动标签，漏洞、APT、勒索一目了然</p>
              </div>
            </div>
            <div class="feature-card">
              <div class="feature-icon" style="background: rgba(245,158,11,0.15); color: #f59e0b;">
                <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M10.29 3.86L1.82 18a2 2 0 001.71 3h16.94a2 2 0 001.71-3L13.71 3.86a2 2 0 00-3.42 0z"/><line x1="12" y1="9" x2="12" y2="13"/><line x1="12" y1="17" x2="12.01" y2="17"/></svg>
              </div>
              <div>
                <h4>CVE 关联</h4>
                <p>自动关联 NVD 漏洞数据库</p>
              </div>
            </div>
            <div class="feature-card">
              <div class="feature-icon" style="background: rgba(236,72,153,0.15); color: #ec4899;">
                <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M22 12h-4l-3 9L9 3l-3 9H2"/></svg>
              </div>
              <div>
                <h4>威胁情报</h4>
                <p>Webhook 推送，安全事件即时通知</p>
              </div>
            </div>
          </div>

          <div class="login-stats">
            <div class="stat-item">
              <span class="stat-num">{{ animatedTotal }}</span>
              <span class="stat-label">安全资讯</span>
            </div>
            <div class="stat-item">
              <span class="stat-num">5</span>
              <span class="stat-label">数据来源</span>
            </div>
            <div class="stat-item">
              <span class="stat-num">24/7</span>
              <span class="stat-label">实时监控</span>
            </div>
          </div>
        </div>
      </div>

      <!-- 右侧：登录表单 -->
      <div class="login-right">
        <div class="login-card">
          <div class="login-header">
            <svg width="36" height="36" viewBox="0 0 24 24" fill="none" stroke="#10b981" stroke-width="2">
              <path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z" />
            </svg>
            <h2>{{ isRegister ? '注册账号' : '欢迎回来' }}</h2>
            <p class="login-sub">{{ isRegister ? '创建您的安全资讯平台账号' : '登录 CyberWatch 安全资讯平台' }}</p>
          </div>

          <el-form :model="form" @submit.prevent="handleSubmit" class="login-form">
            <el-form-item>
              <el-input v-model="form.username" placeholder="用户名" size="large" :prefix-icon="UserIcon" />
            </el-form-item>
            <el-form-item v-if="isRegister">
              <el-input v-model="form.email" placeholder="邮箱 (可选)" size="large" :prefix-icon="EmailIcon" />
            </el-form-item>
            <el-form-item>
              <el-input v-model="form.password" type="password" placeholder="密码" size="large" :prefix-icon="LockIcon" show-password />
            </el-form-item>
            <el-form-item v-if="isRegister">
              <el-input v-model="form.confirmPassword" type="password" placeholder="确认密码" size="large" :prefix-icon="LockIcon" show-password />
            </el-form-item>

            <div v-if="!isRegister" class="login-options">
              <el-checkbox v-model="rememberMe">记住密码</el-checkbox>
              <a class="forgot-link" @click="ElMessage.info('请联系管理员重置密码')">忘记密码？</a>
            </div>

            <el-button type="primary" size="large" class="submit-btn" :loading="loading" native-type="submit">
              {{ isRegister ? '注册' : '登录' }}
            </el-button>
          </el-form>

          <div class="login-divider">
            <span>或者</span>
          </div>

          <div class="social-login">
            <button class="social-btn" @click="ElMessage.info('暂未开放')">
              <svg width="18" height="18" viewBox="0 0 24 24" fill="currentColor"><path d="M12 0C5.37 0 0 5.37 0 12c0 5.3 3.438 9.8 8.205 11.385.6.113.82-.258.82-.577 0-.285-.01-1.04-.015-2.04-3.338.724-4.042-1.61-4.042-1.61-.546-1.385-1.335-1.755-1.335-1.755-1.087-.744.084-.729.084-.729 1.205.084 1.838 1.236 1.838 1.236 1.07 1.835 2.809 1.305 3.495.998.108-.776.417-1.305.76-1.605-2.665-.3-5.466-1.332-5.466-5.93 0-1.31.465-2.38 1.235-3.22-.135-.303-.54-1.523.105-3.176 0 0 1.005-.322 3.3 1.23.96-.267 1.98-.399 3-.405 1.02.006 2.04.138 3 .405 2.28-1.552 3.285-1.23 3.285-1.23.645 1.653.24 2.873.12 3.176.765.84 1.23 1.91 1.23 3.22 0 4.61-2.805 5.625-5.475 5.92.42.36.81 1.096.81 2.22 0 1.605-.015 2.896-.015 3.286 0 .315.21.69.825.57C20.565 21.795 24 17.295 24 12c0-6.63-5.37-12-12-12z"/></svg>
              GitHub
            </button>
            <button class="social-btn" @click="ElMessage.info('暂未开放')">
              <svg width="18" height="18" viewBox="0 0 24 24" fill="currentColor"><path d="M8.691 2.188C3.891 2.188 0 5.476 0 9.53c0 2.212 1.17 4.203 3.002 5.55a.59.59 0 01.213.665l-.39 1.48c-.019.07-.048.141-.048.213 0 .163.13.295.29.295a.326.326 0 00.167-.054l1.903-1.114a.864.864 0 01.717-.098 10.16 10.16 0 002.837.403c.276 0 .543-.027.811-.05-.857-2.578.157-4.972 1.932-6.446 1.703-1.415 3.882-1.98 5.853-1.838-.576-3.583-4.196-6.348-8.596-6.348zM5.785 5.991c.642 0 1.162.529 1.162 1.18a1.17 1.17 0 01-1.162 1.178A1.17 1.17 0 014.623 7.17c0-.651.52-1.18 1.162-1.18zm5.813 0c.642 0 1.162.529 1.162 1.18a1.17 1.17 0 01-1.162 1.178 1.17 1.17 0 01-1.162-1.178c0-.651.52-1.18 1.162-1.18zm3.08 2.33c-2.38 0-4.51 1.26-5.59 3.27a6.01 6.01 0 00-1.3 1.99c-.13.42-.23.86-.27 1.31.24-.02.48-.04.72-.04 1.36 0 2.73-.41 3.85-1.08.48.22 1.01.35 1.56.35.56 0 1.09-.13 1.57-.36 1.11.67 2.49 1.08 3.85 1.08.24 0 .48.02.72.04-.04-.45-.14-.89-.27-1.31a6.01 6.01 0 00-1.3-1.99c-1.08-2.01-3.21-3.27-5.59-3.27z"/></svg>
              微信
            </button>
          </div>

          <div class="login-footer">
            <span v-if="isRegister">已有账号？<a @click="isRegister = false">立即登录</a></span>
            <span v-else>没有账号？<a @click="isRegister = true">立即注册</a></span>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, reactive, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { ElMessage } from 'element-plus'
import { User as UserIcon, Lock as LockIcon, Message as EmailIcon } from '@element-plus/icons-vue'
import api from '@/api'

const router = useRouter()
const isRegister = ref(false)
const loading = ref(false)
const rememberMe = ref(false)
const animatedTotal = ref(0)
const form = reactive({ username: '', password: '', email: '', confirmPassword: '' })

onMounted(() => {
  const target = 223
  let current = 0
  const step = Math.ceil(target / 40)
  const timer = setInterval(() => {
    current += step
    if (current >= target) { current = target; clearInterval(timer) }
    animatedTotal.value = current
  }, 30)
})

async function handleSubmit() {
  if (!form.username || !form.password) return ElMessage.warning('请填写用户名和密码')
  if (isRegister.value && form.password !== form.confirmPassword) return ElMessage.warning('两次密码不一致')

  loading.value = true
  try {
    const endpoint = isRegister.value ? '/api/user/register' : '/api/user/login'
    const payload = { username: form.username, password: form.password }
    if (isRegister.value && form.email) payload.email = form.email

    const res = await api.post(endpoint, payload)
    const { token, user_id, username, role } = res.data.data

    localStorage.setItem('token', token)
    localStorage.setItem('user', JSON.stringify({ user_id, username, role }))

    ElMessage.success(isRegister.value ? '注册成功' : '登录成功')
    router.push('/')
    window.dispatchEvent(new Event('storage'))
  } catch (e) {
    ElMessage.error(e.response?.data?.detail || '操作失败')
  } finally {
    loading.value = false
  }
}
</script>

<style scoped>
.login-page {
  min-height: calc(100vh - 56px);
  display: flex;
  align-items: center;
  justify-content: center;
  background: transparent;
  position: relative;
  overflow: hidden;
}

.login-bg { position: absolute; inset: 0; overflow: hidden; z-index: 0; }
.bg-orb {
  position: absolute; border-radius: 50%; filter: blur(80px); opacity: 0.15;
  animation: orbFloat 20s ease-in-out infinite;
}
.bg-orb-1 { width: 500px; height: 500px; background: var(--accent); top: -10%; left: -5%; }
.bg-orb-2 { width: 400px; height: 400px; background: var(--blue); bottom: -10%; right: -5%; animation-delay: -7s; }
.bg-orb-3 { width: 300px; height: 300px; background: #ec4899; top: 50%; left: 50%; animation-delay: -14s; }
@keyframes orbFloat {
  0%, 100% { transform: translate(0, 0) scale(1); }
  33% { transform: translate(30px, -30px) scale(1.05); }
  66% { transform: translate(-20px, 20px) scale(0.95); }
}

.login-container {
  display: grid; grid-template-columns: 1fr 1fr;
  max-width: 1000px; width: 90%; min-height: 580px;
  border-radius: 20px; overflow: hidden;
  background: var(--bg-card); backdrop-filter: blur(20px);
  border: 1px solid var(--border);
  box-shadow: 0 20px 60px rgba(0,0,0,0.3);
  position: relative; z-index: 1;
  animation: cardSlideUp 0.6s cubic-bezier(0.25, 0.46, 0.45, 0.94);
}
@keyframes cardSlideUp { from { opacity: 0; transform: translateY(30px); } to { opacity: 1; transform: translateY(0); } }

.login-left {
  background: linear-gradient(135deg, rgba(16,185,129,0.08), rgba(6,182,212,0.05));
  padding: 40px 36px; display: flex; flex-direction: column; justify-content: center;
  border-right: 1px solid var(--border);
}
.login-left-content { animation: fadeInLeft 0.8s ease 0.2s both; }
@keyframes fadeInLeft { from { opacity: 0; transform: translateX(-20px); } to { opacity: 1; transform: translateX(0); } }

.login-brand { margin-bottom: 32px; }
.login-brand svg { color: var(--accent); margin-bottom: 12px; }
.login-brand h1 { font-size: 28px; font-weight: 800; margin: 0 0 4px; background: var(--gradient-accent); -webkit-background-clip: text; -webkit-text-fill-color: transparent; background-clip: text; }
.login-brand p { color: var(--text-dim); font-size: 14px; margin: 0; }

.feature-cards { display: flex; flex-direction: column; gap: 12px; margin-bottom: 28px; }
.feature-card {
  display: flex; align-items: center; gap: 14px; padding: 12px 14px;
  border-radius: 12px; background: rgba(255,255,255,0.03); border: 1px solid var(--border);
  transition: all 0.3s;
}
.feature-card:hover { background: var(--accent-dim); border-color: var(--border-hover); transform: translateX(4px); }
.feature-icon { width: 42px; height: 42px; border-radius: 10px; flex-shrink: 0; display: flex; align-items: center; justify-content: center; }
.feature-card h4 { color: var(--text-primary); font-size: 14px; margin: 0 0 2px; }
.feature-card p { color: var(--text-dim); font-size: 12px; margin: 0; }

.login-stats { display: flex; gap: 20px; padding-top: 20px; border-top: 1px solid var(--border); }
.stat-item { text-align: center; flex: 1; }
.stat-num { display: block; font-size: 24px; font-weight: 800; background: var(--gradient-accent); -webkit-background-clip: text; -webkit-text-fill-color: transparent; background-clip: text; }
.stat-label { font-size: 11px; color: var(--text-dim); }

.login-right { padding: 40px 36px; display: flex; align-items: center; justify-content: center; animation: fadeInRight 0.8s ease 0.3s both; }
@keyframes fadeInRight { from { opacity: 0; transform: translateX(20px); } to { opacity: 1; transform: translateX(0); } }

.login-card { width: 100%; max-width: 360px; }
.login-header { text-align: center; margin-bottom: 28px; }
.login-header h2 { margin: 12px 0 4px; color: var(--text-primary); font-size: 22px; font-weight: 700; }
.login-sub { color: var(--text-dim); font-size: 13px; }

.login-form :deep(.el-input__wrapper) { background: var(--bg-glass); border: 1px solid var(--border); border-radius: 10px; box-shadow: none; transition: all 0.3s ease; }
.login-form :deep(.el-input__wrapper:hover), .login-form :deep(.el-input__wrapper.is-focus) { border-color: var(--accent); box-shadow: 0 0 0 3px var(--accent-dim); }
.login-form :deep(.el-input__inner) { color: var(--text-primary); }

.login-options { display: flex; justify-content: space-between; align-items: center; margin-bottom: 8px; font-size: 13px; }
.login-options :deep(.el-checkbox__label) { color: var(--text-secondary); font-size: 13px; }
.forgot-link { color: var(--accent); cursor: pointer; text-decoration: none; font-size: 13px; }
.forgot-link:hover { text-decoration: underline; }

.submit-btn { width: 100%; margin-top: 8px; background: var(--gradient-accent) !important; border: none !important; border-radius: 10px !important; font-weight: 600 !important; font-size: 15px !important; box-shadow: 0 4px 15px var(--accent-glow); transition: all 0.3s ease !important; }
.submit-btn:hover { transform: translateY(-1px); box-shadow: 0 6px 20px var(--accent-glow) !important; }

.login-divider { display: flex; align-items: center; gap: 12px; margin: 20px 0; color: var(--text-dim); font-size: 12px; }
.login-divider::before, .login-divider::after { content: ''; flex: 1; height: 1px; background: var(--border); }

.social-login { display: flex; gap: 10px; margin-bottom: 20px; }
.social-btn {
  flex: 1; display: flex; align-items: center; justify-content: center; gap: 8px;
  padding: 10px; border: 1px solid var(--border); border-radius: 10px;
  background: transparent; color: var(--text-secondary); font-size: 13px;
  cursor: pointer; transition: all 0.3s;
}
.social-btn:hover { border-color: var(--accent); color: var(--text-primary); background: var(--accent-dim); }

.login-footer { text-align: center; font-size: 13px; color: var(--text-dim); }
.login-footer a { color: var(--accent); cursor: pointer; text-decoration: none; }
.login-footer a:hover { text-decoration: underline; }

@media (max-width: 768px) {
  .login-container { grid-template-columns: 1fr; min-height: auto; }
  .login-left { display: none; }
  .login-right { padding: 32px 24px; }
}
</style>
