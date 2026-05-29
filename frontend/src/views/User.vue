<template>
  <div class="user-page">
    <div class="user-container">
      <!-- 用户信息卡 -->
      <div class="user-info-card">
        <div class="user-avatar">
          <svg width="40" height="40" viewBox="0 0 24 24" fill="none" stroke="#10b981" stroke-width="2">
            <path d="M20 21v-2a4 4 0 00-4-4H8a4 4 0 00-4 4v2" /><circle cx="12" cy="7" r="4" />
          </svg>
        </div>
        <div>
          <h3>{{ user?.username || '未登录' }}</h3>
          <p class="user-id">ID: {{ user?.user_id || '-' }}</p>
        </div>
      </div>

      <!-- Tab 切换 -->
      <el-tabs v-model="activeTab" class="user-tabs">
        <!-- 关键词订阅 -->
        <el-tab-pane label="关键词订阅" name="subs">
          <div class="sub-form">
            <el-input v-model="newKeyword" placeholder="输入关键词" size="default" style="width: 200px;" />
            <el-input v-model="newWebhook" placeholder="Webhook URL (可选)" size="default" style="flex:1;" />
            <el-input v-model="newEmail" placeholder="邮箱地址 (可选)" size="default" style="width: 200px;" />
            <el-button type="primary" @click="addSub">添加</el-button>
          </div>
          <p class="sub-hint">配置关键词后，系统会在采集到匹配资讯时通过 Webhook 或邮件通知您</p>
          <el-table :data="subscriptions" style="width: 100%; margin-top: 16px;" empty-text="暂无订阅">
            <el-table-column prop="keyword" label="关键词" width="140" />
            <el-table-column prop="webhook_url" label="Webhook URL" min-width="150" />
            <el-table-column prop="email" label="邮箱" width="180" />
            <el-table-column label="状态" width="80">
              <template #default="{ row }">
                <el-tag :type="row.is_active ? 'success' : 'info'" size="small">
                  {{ row.is_active ? '启用' : '停用' }}
                </el-tag>
              </template>
            </el-table-column>
            <el-table-column label="操作" width="80">
              <template #default="{ row }">
                <el-button type="danger" size="small" text @click="delSub(row.id)">删除</el-button>
              </template>
            </el-table-column>
          </el-table>
        </el-tab-pane>

        <!-- 我的收藏 -->
        <el-tab-pane label="我的收藏" name="bookmarks">
          <div v-if="bookmarks.length" class="bookmark-list">
            <div v-for="b in bookmarks" :key="b.id" class="bookmark-item" @click="openUrl(b.url)">
              <h4>{{ b.title }}</h4>
              <p>{{ b.source }} | {{ b.publish_time }}</p>
            </div>
          </div>
          <el-empty v-else description="暂无收藏" />
        </el-tab-pane>

        <!-- 阅读历史 -->
        <el-tab-pane label="阅读历史" name="history">
          <div v-if="history.length" class="history-list">
            <div v-for="h in history" :key="h.news_id" class="history-item" @click="openUrl(h.url)">
              <h4>{{ h.title }}</h4>
              <p>{{ h.source }} | 阅读于 {{ h.read_at }}</p>
            </div>
          </div>
          <el-empty v-else description="暂无阅读记录" />
        </el-tab-pane>
      </el-tabs>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { ElMessage } from 'element-plus'
import api from '@/api'

const router = useRouter()
const user = ref(null)
const activeTab = ref('subs')
const token = ref('')

const subscriptions = ref([])
const bookmarks = ref([])
const history = ref([])
const newKeyword = ref('')
const newWebhook = ref('')
const newEmail = ref('')

function auth() {
  const t = localStorage.getItem('token')
  const u = localStorage.getItem('user')
  if (!t || !u) { router.push('/login'); return false }
  token.value = t
  user.value = JSON.parse(u)
  return true
}

function headers() {
  return { headers: { Authorization: `Bearer ${token.value}` } }
}

async function loadSubs() {
  try {
    const res = await api.get('/api/user/subscriptions', headers())
    subscriptions.value = res.data.data || []
  } catch (e) { console.error(e) }
}

async function addSub() {
  if (!newKeyword.value.trim()) return ElMessage.warning('请输入关键词')
  if (!newWebhook.value.trim() && !newEmail.value.trim()) return ElMessage.warning('请至少填写 Webhook URL 或邮箱地址')
  try {
    await api.post('/api/user/subscriptions', {
      keyword: newKeyword.value,
      webhook_url: newWebhook.value || null,
      email: newEmail.value || null
    }, headers())
    newKeyword.value = ''
    newWebhook.value = ''
    newEmail.value = ''
    ElMessage.success('添加成功')
    loadSubs()
  } catch (e) { ElMessage.error(e.response?.data?.detail || '添加失败') }
}

async function delSub(id) {
  try {
    await api.delete(`/api/user/subscriptions/${id}`, headers())
    ElMessage.success('已删除')
    loadSubs()
  } catch (e) { ElMessage.error('删除失败') }
}

async function loadBookmarks() {
  try {
    const res = await api.get('/api/user/bookmarks', headers())
    bookmarks.value = res.data.data || []
  } catch (e) { console.error(e) }
}

async function loadHistory() {
  try {
    const res = await api.get('/api/user/history', headers())
    history.value = res.data.data || []
  } catch (e) { console.error(e) }
}

function openUrl(url) {
  if (url) window.open(url, '_blank')
}

onMounted(() => {
  if (auth()) {
    loadSubs()
    loadBookmarks()
    loadHistory()
  }
})
</script>

<style scoped>
.user-page {
  min-height: calc(100vh - 56px);
  background: transparent;
  padding: 32px 28px;
}

.user-container {
  max-width: 900px;
  margin: 0 auto;
}

.user-info-card {
  display: flex;
  align-items: center;
  gap: 16px;
  padding: 24px;
  background: var(--bg-card);
  backdrop-filter: blur(16px);
  -webkit-backdrop-filter: blur(16px);
  border: 1px solid var(--border);
  border-radius: 14px;
  margin-bottom: 24px;
  transition: background 0.4s ease;
}

.user-avatar {
  width: 64px;
  height: 64px;
  border-radius: 50%;
  background: rgba(16,185,129,0.1);
  display: flex;
  align-items: center;
  justify-content: center;
}

.user-info-card h3 {
  color: var(--text-primary);
  margin: 0;
}

.user-id {
  color: var(--text-dim);
  font-size: 12px;
  margin-top: 4px;
}

.user-tabs :deep(.el-tabs__item) {
  color: var(--text-secondary);
}

.user-tabs :deep(.el-tabs__item.is-active) {
  color: var(--accent);
}

.user-tabs :deep(.el-tabs__active-bar) {
  background: var(--accent);
}

.tab-header {
  display: flex;
  gap: 10px;
  align-items: center;
}

.sub-form {
  display: flex;
  gap: 10px;
  align-items: center;
  flex-wrap: wrap;
}

.sub-hint {
  color: var(--text-dim);
  font-size: 12px;
  margin: 8px 0 0;
}

.tab-header :deep(.el-input__wrapper) {
  background: var(--bg-glass);
  border: 1px solid var(--border);
  box-shadow: none;
}

.tab-header :deep(.el-input__inner) {
  color: var(--text-primary);
}

.bookmark-list, .history-list {
  display: flex;
  flex-direction: column;
  gap: 10px;
  margin-top: 12px;
}

.bookmark-item, .history-item {
  padding: 16px 20px;
  background: var(--bg-card);
  backdrop-filter: blur(12px);
  -webkit-backdrop-filter: blur(12px);
  border: 1px solid var(--border);
  border-radius: 10px;
  cursor: pointer;
  transition: all 0.3s ease;
}

.bookmark-item:hover, .history-item:hover {
  border-color: var(--border-hover);
  background: var(--bg-card-hover);
  transform: translateY(-2px);
  box-shadow: var(--shadow-card);
}

.bookmark-item h4, .history-item h4 {
  color: var(--text-primary);
  font-size: 14px;
  margin: 0 0 4px;
}

.bookmark-item p, .history-item p {
  color: var(--text-dim);
  font-size: 12px;
  margin: 0;
}

:deep(.el-table) {
  background: transparent;
  --el-table-bg-color: transparent;
  --el-table-tr-bg-color: transparent;
  --el-table-header-bg-color: var(--bg-glass);
  --el-table-text-color: var(--text-secondary);
  --el-table-header-text-color: var(--text-secondary);
  --el-table-border-color: var(--border);
  --el-table-row-hover-bg-color: var(--accent-dim);
}

:deep(.el-empty__description p) {
  color: var(--text-dim);
}
</style>
