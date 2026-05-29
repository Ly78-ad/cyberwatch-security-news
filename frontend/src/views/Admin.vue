<template>
  <div class="admin-page">
    <div class="admin-container">
      <!-- 未登录或非管理员：显示登录表单 -->
      <div v-if="!isAdmin" class="admin-login-card">
        <div class="admin-login-header">
          <svg width="40" height="40" viewBox="0 0 24 24" fill="none" stroke="#10b981" stroke-width="2">
            <rect x="3" y="11" width="18" height="11" rx="2" ry="2" /><path d="M7 11V7a5 5 0 0110 0v4" />
          </svg>
          <h2>管理员登录</h2>
          <p>请输入管理员账号以访问管理面板</p>
        </div>
        <el-form :model="loginForm" @submit.prevent="handleAdminLogin" class="admin-login-form">
          <el-form-item>
            <el-input v-model="loginForm.username" placeholder="管理员账号" size="large" />
          </el-form-item>
          <el-form-item>
            <el-input v-model="loginForm.password" type="password" placeholder="密码" size="large" show-password />
          </el-form-item>
          <el-button type="primary" size="large" class="submit-btn" :loading="loginLoading" native-type="submit">
            登录管理面板
          </el-button>
        </el-form>
      </div>

      <!-- 已登录且是管理员：显示管理面板 -->
      <template v-else>
        <h2 class="admin-title">
          <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
            <circle cx="12" cy="12" r="3" /><path d="M19.4 15a1.65 1.65 0 00.33 1.82l.06.06a2 2 0 010 2.83 2 2 0 01-2.83 0l-.06-.06a1.65 1.65 0 00-1.82-.33 1.65 1.65 0 00-1 1.51V21a2 2 0 01-2 2 2 2 0 01-2-2v-.09A1.65 1.65 0 009 19.4a1.65 1.65 0 00-1.82.33l-.06.06a2 2 0 01-2.83 0 2 2 0 010-2.83l.06-.06A1.65 1.65 0 004.68 15a1.65 1.65 0 00-1.51-1H3a2 2 0 01-2-2 2 2 0 012-2h.09A1.65 1.65 0 004.6 9a1.65 1.65 0 00-.33-1.82l-.06-.06a2 2 0 010-2.83 2 2 0 012.83 0l.06.06A1.65 1.65 0 009 4.68a1.65 1.65 0 001-1.51V3a2 2 0 012-2 2 2 0 012 2v.09a1.65 1.65 0 001 1.51 1.65 1.65 0 001.82-.33l.06-.06a2 2 0 012.83 0 2 2 0 010 2.83l-.06.06A1.65 1.65 0 0019.4 9a1.65 1.65 0 001.51 1H21a2 2 0 012 2 2 2 0 01-2 2h-.09a1.65 1.65 0 00-1.51 1z" />
          </svg>
          管理面板
        </h2>

        <el-tabs v-model="activeTab" class="admin-tabs">
          <!-- Tab 1: 数据概览 -->
          <el-tab-pane label="数据概览" name="dashboard">
            <div class="stats-cards">
              <div class="stat-card">
                <div class="stat-num">{{ statsInfo?.total || '-' }}</div>
                <div class="stat-label">资讯总量</div>
              </div>
              <div class="stat-card" v-for="s in (statsInfo?.sources || [])" :key="s.source">
                <div class="stat-num">{{ s.count }}</div>
                <div class="stat-label">{{ s.source }}</div>
              </div>
              <div class="stat-card">
                <div class="stat-num">{{ userList.length || '-' }}</div>
                <div class="stat-label">注册用户</div>
              </div>
            </div>
            <div class="chart-grid">
              <div class="chart-box">
                <h4>来源分布</h4>
                <div ref="sourceChartRef" class="chart-area"></div>
              </div>
              <div class="chart-box">
                <h4>标签分布</h4>
                <div ref="tagChartRef" class="chart-area"></div>
              </div>
              <div class="chart-box chart-wide">
                <h4>每日趋势（近14天）</h4>
                <div ref="trendChartRef" class="chart-area"></div>
              </div>
            </div>
            <div class="hot-news" v-if="hotNews.length">
              <h4>热门资讯 Top10</h4>
              <div v-for="(h, i) in hotNews" :key="h.id" class="hot-item">
                <span class="hot-rank">{{ i + 1 }}</span>
                <span class="hot-title">{{ h.title }}</span>
                <span class="hot-source">{{ h.source }}</span>
                <span class="hot-count">{{ h.bookmark_count }} 收藏</span>
              </div>
            </div>
            <div class="api-link" style="margin-top: 20px;">
              <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M18 13v6a2 2 0 01-2 2H5a2 2 0 01-2-2V8a2 2 0 012-2h6" /><polyline points="15 3 21 3 21 9" /><line x1="10" y1="14" x2="21" y2="3" /></svg>
              <a href="http://localhost:8000/docs" target="_blank">打开 FastAPI 交互式文档 (Swagger UI)</a>
            </div>
          </el-tab-pane>

          <!-- 用户管理 -->
          <el-tab-pane label="用户管理" name="users">
            <el-table :data="userList" style="width: 100%;" empty-text="暂无用户">
              <el-table-column prop="id" label="ID" width="60" />
              <el-table-column prop="username" label="用户名" width="140" />
              <el-table-column prop="email" label="邮箱" />
              <el-table-column label="角色" width="120">
                <template #default="{ row }">
                  <el-tag :type="row.role === 'admin' ? 'danger' : 'info'" size="small">
                    {{ row.role === 'admin' ? '管理员' : '普通用户' }}
                  </el-tag>
                </template>
              </el-table-column>
              <el-table-column prop="created_at" label="注册时间" width="170" />
              <el-table-column label="操作" width="220">
                <template #default="{ row }">
                  <el-select v-if="row.username !== '123456'" v-model="row.role" size="small" style="width: 100px; margin-right: 8px;" @change="changeRole(row)">
                    <el-option label="普通用户" value="user" />
                    <el-option label="管理员" value="admin" />
                  </el-select>
                  <el-button v-if="row.username !== '123456'" type="warning" size="small" text @click="resetPwd(row)">重置密码</el-button>
                  <el-button v-if="row.username !== '123456'" type="danger" size="small" text @click="deleteUser(row)">删除</el-button>
                </template>
              </el-table-column>
            </el-table>
          </el-tab-pane>

          <!-- 资讯管理 -->
          <el-tab-pane label="资讯管理" name="news">
            <div class="source-tabs">
              <button v-for="s in newsSourceTabs" :key="s.value" class="source-tab" :class="{ active: newsSource === s.value }" @click="newsSource = s.value; loadNews(1)">
                {{ s.label }}
                <span class="source-tab-count">{{ s.count }}</span>
              </button>
            </div>
            <div class="toolbar" style="margin-top: 12px;">
              <el-input v-model="newsSearch" placeholder="搜索标题..." size="default" style="width: 220px;" @keyup.enter="loadNews(1)" clearable />
              <el-button type="primary" size="default" @click="loadNews(1)">查询</el-button>
            </div>
            <el-table :data="newsList" style="width: 100%; margin-top: 12px;" empty-text="暂无资讯">
              <el-table-column prop="id" label="ID" width="60" />
              <el-table-column prop="title" label="标题" show-overflow-tooltip>
                <template #default="{ row }">
                  <a class="news-title-link" @click="viewNews(row)">{{ row.title }}</a>
                </template>
              </el-table-column>
              <el-table-column prop="source" label="来源" width="100">
                <template #default="{ row }">
                  <el-tag size="small" :type="sourceTagType(row.source)">{{ row.source }}</el-tag>
                </template>
              </el-table-column>
              <el-table-column prop="publish_time" label="发布时间" width="170" />
              <el-table-column label="操作" width="80">
                <template #default="{ row }">
                  <el-button type="danger" size="small" text @click="deleteNews(row)">删除</el-button>
                </template>
              </el-table-column>
            </el-table>
            <el-pagination v-if="newsTotal > newsPageSize" layout="prev, pager, next" :total="newsTotal" :page-size="newsPageSize" :current-page="newsPage" @current-change="loadNews" style="margin-top: 16px; justify-content: center;" />
          </el-tab-pane>

          <!-- RSS 源管理 -->
          <el-tab-pane label="RSS 源管理" name="rss">
            <el-button type="primary" size="default" @click="openRssDialog()" style="margin-bottom: 14px;">添加 RSS 源</el-button>
            <el-table :data="rssList" style="width: 100%;" empty-text="暂无 RSS 源">
              <el-table-column prop="id" label="ID" width="60" />
              <el-table-column prop="name" label="名称" width="140" />
              <el-table-column prop="url" label="URL" show-overflow-tooltip />
              <el-table-column label="状态" width="80">
                <template #default="{ row }">
                  <el-tag :type="row.is_active ? 'success' : 'info'" size="small">{{ row.is_active ? '启用' : '禁用' }}</el-tag>
                </template>
              </el-table-column>
              <el-table-column label="操作" width="150">
                <template #default="{ row }">
                  <el-button type="primary" size="small" text @click="openRssDialog(row)">编辑</el-button>
                  <el-button type="danger" size="small" text @click="deleteRss(row)">删除</el-button>
                </template>
              </el-table-column>
            </el-table>
          </el-tab-pane>

          <!-- 操作日志 -->
          <el-tab-pane label="操作日志" name="logs">
            <el-table :data="logList" style="width: 100%;" empty-text="暂无日志">
              <el-table-column prop="id" label="ID" width="60" />
              <el-table-column prop="admin_user" label="操作人" width="100" />
              <el-table-column prop="action" label="操作" width="120" />
              <el-table-column prop="detail" label="详情" />
              <el-table-column prop="created_at" label="时间" width="170" />
            </el-table>
            <el-pagination v-if="logTotal > logPageSize" layout="prev, pager, next" :total="logTotal" :page-size="logPageSize" :current-page="logPage" @current-change="loadLogs" style="margin-top: 16px; justify-content: center;" />
          </el-tab-pane>

          <!-- 系统配置 -->
          <el-tab-pane label="系统配置" name="config">
            <h4 class="config-section-title">基本配置</h4>
            <el-form label-width="140px" class="config-form">
              <el-form-item label="采集频率（分钟）">
                <el-input-number v-model="configForm.crawl_interval_minutes" :min="5" :max="1440" />
              </el-form-item>
              <el-form-item label="NVD API Key">
                <el-input v-model="configForm.nvd_api_key" placeholder="可选，留空使用无 Key 模式" />
              </el-form-item>
              <el-form-item label="站点名称">
                <el-input v-model="configForm.site_name" />
              </el-form-item>
            </el-form>

            <h4 class="config-section-title">邮件通知配置</h4>
            <el-form label-width="140px" class="config-form">
              <el-form-item label="SMTP 服务器">
                <el-input v-model="configForm.smtp_host" placeholder="如: smtp.qq.com" />
              </el-form-item>
              <el-form-item label="SMTP 端口">
                <el-input-number v-model="configForm.smtp_port" :min="1" :max="65535" />
              </el-form-item>
              <el-form-item label="SSL 加密">
                <el-switch v-model="configForm.smtp_ssl" active-text="是" inactive-text="否" />
              </el-form-item>
              <el-form-item label="发件人邮箱">
                <el-input v-model="configForm.smtp_from" placeholder="如: your-email@qq.com" />
              </el-form-item>
              <el-form-item label="SMTP 用户名">
                <el-input v-model="configForm.smtp_user" placeholder="通常与发件人邮箱相同" />
              </el-form-item>
              <el-form-item label="SMTP 密码/授权码">
                <el-input v-model="configForm.smtp_password" type="password" placeholder="邮箱授权码" show-password />
              </el-form-item>
              <el-form-item>
                <el-button type="primary" :loading="configSaving" @click="saveConfig">保存配置</el-button>
                <el-button :loading="emailTesting" @click="testEmail">测试邮件配置</el-button>
              </el-form-item>
            </el-form>
          </el-tab-pane>
        </el-tabs>
      </template>

      <!-- RSS 源编辑弹窗 -->
      <el-dialog v-model="rssDialogVisible" :title="rssEditingId ? '编辑 RSS 源' : '添加 RSS 源'" width="460px" class="rss-dialog">
        <el-form :model="rssForm" label-width="60px">
          <el-form-item label="名称">
            <el-input v-model="rssForm.name" placeholder="如：SeeBug" />
          </el-form-item>
          <el-form-item label="URL">
            <el-input v-model="rssForm.url" placeholder="https://..." />
          </el-form-item>
          <el-form-item label="启用">
            <el-switch v-model="rssForm.is_active" :active-value="1" :inactive-value="0" />
          </el-form-item>
        </el-form>
        <template #footer>
          <el-button @click="rssDialogVisible = false">取消</el-button>
          <el-button type="primary" :loading="rssSaving" @click="saveRss">保存</el-button>
        </template>
      </el-dialog>

      <!-- 资讯详情弹窗 -->
      <el-dialog v-model="newsDetailVisible" :title="null" width="640px" class="news-detail-dialog" :show-close="false" destroy-on-close>
        <template v-if="newsDetailItem">
          <div class="detail-header">
            <el-tag :type="sourceTagType(newsDetailItem.source)" size="small">{{ newsDetailItem.source }}</el-tag>
            <button class="detail-close" @click="newsDetailVisible = false">
              <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><line x1="18" y1="6" x2="6" y2="18"/><line x1="6" y1="6" x2="18" y2="18"/></svg>
            </button>
          </div>
          <h2 class="detail-title">{{ newsDetailItem.title }}</h2>
          <div class="detail-meta">
            <span class="detail-time">{{ newsDetailItem.publish_time || '' }}</span>
          </div>
          <div class="detail-body">
            <p v-if="newsDetailContent" v-html="newsDetailContent"></p>
            <p v-else>{{ newsDetailItem.summary || '暂无内容' }}</p>
          </div>
        </template>
        <template #footer>
          <el-button v-if="newsDetailItem?.url" type="primary" class="detail-btn" @click="openNewsUrl">
            查看原文
          </el-button>
        </template>
      </el-dialog>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted, nextTick, watch } from 'vue'
import { useRouter } from 'vue-router'
import { ElMessage, ElMessageBox } from 'element-plus'
import api from '@/api'
import * as echarts from 'echarts'

const router = useRouter()

const isAdmin = computed(() => {
  const u = localStorage.getItem('user')
  if (!u) return false
  try { return JSON.parse(u).role === 'admin' } catch { return false }
})

const activeTab = ref('dashboard')
const token = () => localStorage.getItem('token')
const authH = () => ({ headers: { Authorization: `Bearer ${token()}` } })

// ── 登录 ──
const loginForm = ref({ username: '', password: '' })
const loginLoading = ref(false)

async function handleAdminLogin() {
  if (!loginForm.value.username || !loginForm.value.password) return ElMessage.warning('请输入账号和密码')
  loginLoading.value = true
  try {
    const res = await api.post('/api/user/login', loginForm.value)
    const { token: t, user_id, username, role } = res.data.data
    if (role !== 'admin') { ElMessage.error('该账号不是管理员'); return }
    localStorage.setItem('token', t)
    localStorage.setItem('user', JSON.stringify({ user_id, username, role }))
    window.dispatchEvent(new Event('storage'))
    ElMessage.success('管理员登录成功')
    // 跳转到首页
    router.push('/')
  } catch (e) { ElMessage.error(e.response?.data?.detail || '登录失败') }
  finally { loginLoading.value = false }
}

// ── 数据概览 ──
const statsInfo = ref(null)
const hotNews = ref([])
const sourceChartRef = ref(null)
const tagChartRef = ref(null)
const trendChartRef = ref(null)

async function loadStats() {
  try { const r = await api.get('/api/stats'); statsInfo.value = r.data.data } catch {}
}

async function loadHotNews() {
  try { const r = await api.get('/api/admin/hot-news', authH()); hotNews.value = r.data.data || [] } catch {}
}

function renderCharts() {
  if (!statsInfo.value) return
  const { sources, tags, trend } = statsInfo.value

  // 来源饼图
  if (sourceChartRef.value) {
    const c = echarts.init(sourceChartRef.value)
    c.setOption({
      tooltip: { trigger: 'item' },
      series: [{
        type: 'pie', radius: ['40%', '70%'], center: ['50%', '55%'],
        itemStyle: { borderRadius: 6, borderColor: 'transparent', borderWidth: 2 },
        label: { color: '#8892b0', fontSize: 11 },
        data: sources.map(s => ({ name: s.source, value: s.count })),
      }],
    })
  }

  // 标签柱状图
  if (tagChartRef.value && tags?.length) {
    const c = echarts.init(tagChartRef.value)
    const filtered = tags.filter(t => !['positive', 'negative', 'neutral'].includes(t.tag))
    c.setOption({
      tooltip: { trigger: 'axis' },
      grid: { left: 40, right: 10, top: 10, bottom: 30 },
      xAxis: { type: 'category', data: filtered.map(t => t.tag), axisLabel: { color: '#8892b0', fontSize: 10, rotate: 30 } },
      yAxis: { type: 'value', axisLabel: { color: '#8892b0' }, splitLine: { lineStyle: { color: 'rgba(255,255,255,0.06)' } } },
      series: [{ type: 'bar', data: filtered.map(t => t.count), itemStyle: { color: '#10b981', borderRadius: [4, 4, 0, 0] } }],
    })
  }

  // 趋势折线图
  if (trendChartRef.value && trend?.length) {
    const c = echarts.init(trendChartRef.value)
    c.setOption({
      tooltip: { trigger: 'axis' },
      grid: { left: 40, right: 20, top: 10, bottom: 30 },
      xAxis: { type: 'category', data: trend.map(t => t.date), axisLabel: { color: '#8892b0', fontSize: 10 } },
      yAxis: { type: 'value', axisLabel: { color: '#8892b0' }, splitLine: { lineStyle: { color: 'rgba(255,255,255,0.06)' } } },
      series: [{
        type: 'line', data: trend.map(t => t.count), smooth: true,
        lineStyle: { color: '#10b981', width: 2 },
        areaStyle: { color: new echarts.graphic.LinearGradient(0, 0, 0, 1, [{ offset: 0, color: 'rgba(16,185,129,0.3)' }, { offset: 1, color: 'rgba(16,185,129,0.02)' }]) },
        itemStyle: { color: '#10b981' },
      }],
    })
  }
}

// ── 用户管理 ──
const userList = ref([])

async function loadUsers() {
  try { const r = await api.get('/api/admin/users', authH()); userList.value = r.data.data?.list || [] } catch {}
}

async function changeRole(row) {
  try {
    await api.put(`/api/admin/users/${row.id}/role`, { role: row.role }, authH())
    ElMessage.success('角色已更新')
  } catch (e) { ElMessage.error(e.response?.data?.detail || '修改失败'); loadUsers() }
}

async function resetPwd(row) {
  try {
    await ElMessageBox.confirm(`确定重置 ${row.username} 的密码为 123456？`, '重置密码', { type: 'warning' })
    await api.post(`/api/admin/users/${row.id}/reset-password`, null, authH())
    ElMessage.success('密码已重置为 123456')
  } catch {}
}

async function deleteUser(row) {
  try {
    await ElMessageBox.confirm(`确定删除用户 ${row.username}？此操作不可恢复。`, '删除用户', { type: 'error' })
    await api.delete(`/api/admin/users/${row.id}`, authH())
    ElMessage.success('用户已删除')
    loadUsers()
  } catch {}
}

// ── 资讯管理 ──
const newsList = ref([])
const newsTotal = ref(0)
const newsPage = ref(1)
const newsPageSize = ref(20)
const newsSearch = ref('')
const newsSource = ref('')
const newsSourceTabs = computed(() => {
  const all = statsInfo.value?.sources?.reduce((sum, s) => sum + s.count, 0) || 0
  const tabs = [{ label: '全部', value: '', count: all }]
  const srcCounts = {}
  // 从数据库统计各来源数量
  if (statsInfo.value?.sources) {
    statsInfo.value.sources.forEach(s => { srcCounts[s.source] = s.count })
  }
  // 添加 IT之家
  const allSources = ['SeeBug', '安全客', '先知社区', '安全脉搏', 'IT之家']
  allSources.forEach(name => {
    tabs.push({ label: name, value: name, count: srcCounts[name] || 0 })
  })
  return tabs
})

function sourceTagType(source) {
  const map = { 'SeeBug': 'success', '安全客': 'danger', '先知社区': 'warning', '安全脉搏': 'info', 'IT之家': '' }
  return map[source] || 'info'
}

async function loadNews(page = 1) {
  newsPage.value = page
  const params = { page, size: newsPageSize.value }
  if (newsSearch.value) params.keyword = newsSearch.value
  if (newsSource.value) params.source = newsSource.value
  try { const r = await api.get('/api/admin/news', { ...authH(), params }); newsList.value = r.data.data?.list || []; newsTotal.value = r.data.data?.total || 0 } catch {}
}

const newsDetailVisible = ref(false)
const newsDetailItem = ref(null)
const newsDetailContent = ref('')

async function viewNews(row) {
  newsDetailItem.value = row
  newsDetailContent.value = ''
  newsDetailVisible.value = true
  try {
    const r = await api.get(`/api/news/${row.id}`)
    newsDetailContent.value = r.data.data?.content || r.data.data?.summary || ''
  } catch {}
}

function openNewsUrl() {
  if (newsDetailItem.value?.url) window.open(newsDetailItem.value.url, '_blank')
}

async function deleteNews(row) {
  try {
    await ElMessageBox.confirm(`确定删除资讯「${row.title?.substring(0, 30)}」？`, '删除资讯', { type: 'error' })
    await api.delete(`/api/admin/news/${row.id}`, authH())
    ElMessage.success('资讯已删除')
    loadNews(newsPage.value)
  } catch {}
}

// ── RSS 源管理 ──
const rssList = ref([])
const rssDialogVisible = ref(false)
const rssEditingId = ref(null)
const rssSaving = ref(false)
const rssForm = ref({ name: '', url: '', is_active: 1 })

async function loadRss() {
  try { const r = await api.get('/api/admin/rss-sources', authH()); rssList.value = r.data.data || [] } catch {}
}

function openRssDialog(row) {
  if (row) {
    rssEditingId.value = row.id
    rssForm.value = { name: row.name, url: row.url, is_active: row.is_active ? 1 : 0 }
  } else {
    rssEditingId.value = null
    rssForm.value = { name: '', url: '', is_active: 1 }
  }
  rssDialogVisible.value = true
}

async function saveRss() {
  if (!rssForm.value.name || !rssForm.value.url) return ElMessage.warning('请填写名称和 URL')
  rssSaving.value = true
  try {
    if (rssEditingId.value) {
      await api.put(`/api/admin/rss-sources/${rssEditingId.value}`, rssForm.value, authH())
    } else {
      await api.post('/api/admin/rss-sources', rssForm.value, authH())
    }
    ElMessage.success('保存成功')
    rssDialogVisible.value = false
    loadRss()
  } catch (e) { ElMessage.error(e.response?.data?.detail || '保存失败') }
  finally { rssSaving.value = false }
}

async function deleteRss(row) {
  try {
    await ElMessageBox.confirm(`确定删除 RSS 源「${row.name}」？`, '删除 RSS 源', { type: 'error' })
    await api.delete(`/api/admin/rss-sources/${row.id}`, authH())
    ElMessage.success('已删除')
    loadRss()
  } catch {}
}

// ── 操作日志 ──
const logList = ref([])
const logTotal = ref(0)
const logPage = ref(1)
const logPageSize = ref(20)

async function loadLogs(page = 1) {
  logPage.value = page
  try { const r = await api.get('/api/admin/logs', { ...authH(), params: { page, size: logPageSize.value } }); logList.value = r.data.data?.list || []; logTotal.value = r.data.data?.total || 0 } catch {}
}

// ── 系统配置 ──
const configForm = ref({
  crawl_interval_minutes: 10,
  nvd_api_key: '',
  site_name: 'CyberWatch',
  smtp_host: '',
  smtp_port: 465,
  smtp_ssl: true,
  smtp_from: '',
  smtp_user: '',
  smtp_password: ''
})
const configSaving = ref(false)
const emailTesting = ref(false)

async function loadConfig() {
  try { const r = await api.get('/api/admin/config', authH()); configForm.value = { ...configForm.value, ...r.data.data } } catch {}
}

async function saveConfig() {
  configSaving.value = true
  try {
    await api.put('/api/admin/config', { configs: configForm.value }, authH())
    ElMessage.success('配置已保存')
  } catch (e) { ElMessage.error(e.response?.data?.detail || '保存失败') }
  finally { configSaving.value = false }
}

async function testEmail() {
  emailTesting.value = true
  try {
    const r = await api.post('/api/admin/test-email', {}, authH())
    if (r.data.code === 200) {
      ElMessage.success('测试邮件已发送，请检查收件箱')
    } else {
      ElMessage.error(r.data.message || '测试失败')
    }
  } catch (e) { ElMessage.error(e.response?.data?.detail || '测试失败') }
  finally { emailTesting.value = false }
}

// ── 初始化 ──
function initData() {
  loadStats()
  loadUsers()
  loadHotNews()
  loadNews(1)
  loadRss()
  loadLogs(1)
  loadConfig()
}

watch(activeTab, (tab) => {
  if (tab === 'dashboard') {
    nextTick(() => {
      loadStats()
      loadHotNews()
      setTimeout(renderCharts, 300)
    })
  }
})

onMounted(() => {
  if (isAdmin.value) {
    initData()
    nextTick(() => setTimeout(renderCharts, 500))
  }
})
</script>

<style scoped>
.admin-page {
  min-height: calc(100vh - 56px);
  background: transparent;
  padding: 32px 28px;
}

.admin-container {
  max-width: 1100px;
  margin: 0 auto;
}

/* 登录卡片 */
.admin-login-card {
  max-width: 400px;
  margin: 60px auto;
  padding: 40px;
  background: var(--bg-card);
  backdrop-filter: blur(20px);
  -webkit-backdrop-filter: blur(20px);
  border: 1px solid var(--border);
  border-radius: 16px;
  box-shadow: var(--shadow-card);
}

.admin-login-header { text-align: center; margin-bottom: 28px; }
.admin-login-header h2 { margin: 12px 0 4px; color: var(--text-primary); font-size: 20px; }
.admin-login-header p { color: var(--text-dim); font-size: 13px; }

.admin-login-form :deep(.el-input__wrapper) {
  background: var(--bg-glass);
  border: 1px solid var(--border);
  border-radius: 10px;
  box-shadow: none;
}
.admin-login-form :deep(.el-input__wrapper:hover),
.admin-login-form :deep(.el-input__wrapper.is-focus) {
  border-color: var(--accent);
  box-shadow: 0 0 0 3px var(--accent-dim);
}
.admin-login-form :deep(.el-input__inner) { color: var(--text-primary); }

.submit-btn {
  width: 100%; margin-top: 8px;
  background: var(--gradient-accent) !important;
  border: none !important; border-radius: 10px !important;
  font-weight: 600 !important;
  box-shadow: 0 4px 15px var(--accent-glow);
}
.submit-btn:hover { transform: translateY(-1px); box-shadow: 0 6px 20px var(--accent-glow) !important; }

/* 标题 */
.admin-title {
  display: flex; align-items: center; gap: 10px;
  color: var(--text-primary); font-size: 20px; margin: 0 0 20px;
}
.admin-title svg { color: var(--accent); }

/* Tabs */
.admin-tabs :deep(.el-tabs__item) { color: var(--text-secondary); }
.admin-tabs :deep(.el-tabs__item.is-active) { color: var(--accent); }
.admin-tabs :deep(.el-tabs__active-bar) { background: var(--accent); }

/* 数据概览 */
.stats-cards {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(140px, 1fr));
  gap: 14px;
  margin-bottom: 24px;
}

.stat-card {
  background: var(--bg-card);
  backdrop-filter: blur(12px);
  border: 1px solid var(--border);
  border-radius: 12px;
  padding: 18px 16px;
  text-align: center;
  transition: all 0.3s;
}
.stat-card:hover { border-color: var(--border-hover); transform: translateY(-2px); }
.stat-num { font-size: 26px; font-weight: 700; color: var(--accent); }
.stat-label { font-size: 12px; color: var(--text-secondary); margin-top: 4px; }

.chart-grid {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 16px;
  margin-bottom: 24px;
}
.chart-box {
  background: var(--bg-card);
  backdrop-filter: blur(12px);
  border: 1px solid var(--border);
  border-radius: 12px;
  padding: 18px;
}
.chart-box h4 { color: var(--text-primary); font-size: 14px; margin: 0 0 10px; }
.chart-box.chart-wide { grid-column: 1 / -1; }
.chart-area { width: 100%; height: 240px; }

@media (max-width: 700px) {
  .chart-grid { grid-template-columns: 1fr; }
}

.hot-news {
  background: var(--bg-card);
  backdrop-filter: blur(12px);
  border: 1px solid var(--border);
  border-radius: 12px;
  padding: 18px;
}
.hot-news h4 { color: var(--text-primary); font-size: 14px; margin: 0 0 12px; }
.hot-item {
  display: flex; align-items: center; gap: 10px;
  padding: 10px 0;
  border-bottom: 1px solid var(--border);
}
.hot-item:last-child { border-bottom: none; }
.hot-rank {
  width: 24px; height: 24px; border-radius: 6px;
  background: var(--accent-dim); color: var(--accent);
  font-size: 12px; font-weight: 700;
  display: flex; align-items: center; justify-content: center;
}
.hot-title { flex: 1; color: var(--text-primary); font-size: 13px; overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
.hot-source { font-size: 12px; color: var(--text-dim); }
.hot-count { font-size: 12px; color: var(--accent); min-width: 60px; text-align: right; }

.api-link {
  display: flex; align-items: center; gap: 8px;
  margin-top: 20px; padding: 14px 18px;
  background: var(--bg-card-solid); border: 1px solid var(--border); border-radius: 10px;
}
.api-link svg { color: var(--blue); }
.api-link a { color: var(--blue); text-decoration: none; font-size: 14px; }
.api-link a:hover { text-decoration: underline; }

/* 工具栏 */
.toolbar {
  display: flex; gap: 10px; align-items: center; flex-wrap: wrap;
}
.toolbar :deep(.el-input__wrapper) {
  background: var(--bg-glass); border: 1px solid var(--border); box-shadow: none;
}
.toolbar :deep(.el-input__inner) { color: var(--text-primary); }

/* 来源分页标签 */
.source-tabs {
  display: flex; gap: 6px; flex-wrap: wrap; padding-bottom: 12px; border-bottom: 1px solid var(--border);
}
.source-tab {
  display: inline-flex; align-items: center; gap: 6px; padding: 6px 14px;
  border: 1px solid var(--border); border-radius: 8px; background: transparent;
  color: var(--text-secondary); font-size: 13px; cursor: pointer; transition: all 0.2s;
}
.source-tab:hover { border-color: var(--accent); color: var(--text-primary); }
.source-tab.active { background: var(--accent-dim); border-color: var(--accent); color: var(--accent); font-weight: 600; }
.source-tab-count {
  font-size: 11px; background: var(--bg-glass); padding: 1px 6px; border-radius: 8px;
  color: var(--text-dim); font-family: 'SF Mono', monospace;
}
.source-tab.active .source-tab-count { background: var(--accent); color: #fff; }

/* 资讯标题链接 */
.news-title-link { color: var(--text-primary); cursor: pointer; text-decoration: none; transition: color 0.2s; }
.news-title-link:hover { color: var(--accent); text-decoration: underline; }

/* 资讯详情弹窗 */
.news-detail-dialog :deep(.el-dialog) { background: var(--bg-card-solid) !important; border: 1px solid var(--border); border-radius: 16px; box-shadow: 0 20px 60px rgba(0,0,0,0.5); }
.news-detail-dialog :deep(.el-dialog__body) { padding: 0; }
.news-detail-dialog :deep(.el-dialog__footer) { padding: 0 24px 20px; }
.detail-header { display: flex; align-items: center; gap: 8px; padding: 20px 24px 0; }
.detail-close { margin-left: auto; background: none; border: none; color: var(--text-dim); cursor: pointer; padding: 4px; border-radius: 6px; transition: all 0.2s; }
.detail-close:hover { color: var(--text-primary); background: var(--accent-dim); }
.detail-title { font-size: 18px; font-weight: 700; color: var(--text-primary); line-height: 1.5; margin: 12px 24px 0; }
.detail-meta { display: flex; align-items: center; gap: 10px; padding: 8px 24px 0; }
.detail-time { font-size: 12px; color: var(--text-dim); font-family: 'SF Mono', monospace; }
.detail-body { padding: 16px 24px; max-height: 50vh; overflow-y: auto; }
.detail-body p { font-size: 14px; line-height: 1.8; color: var(--text-secondary); margin: 0; word-break: break-word; }
.detail-btn { background: var(--gradient-accent) !important; border: none !important; border-radius: 10px !important; font-weight: 600 !important; box-shadow: 0 4px 15px var(--accent-glow); }

/* 表格 */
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

/* 配置表单 */
.config-section-title {
  color: var(--text-primary);
  font-size: 15px;
  font-weight: 600;
  margin: 24px 0 16px;
  padding-bottom: 8px;
  border-bottom: 1px solid var(--border);
}

.config-section-title:first-child {
  margin-top: 0;
}

.config-form {
  max-width: 500px;
}
.config-form :deep(.el-input__wrapper) {
  background: var(--bg-glass); border: 1px solid var(--border); box-shadow: none;
}
.config-form :deep(.el-input__inner) { color: var(--text-primary); }
.config-form :deep(.el-input-number) { width: 180px; }
.config-form .el-button {
  background: var(--gradient-accent) !important;
  border: none !important; border-radius: 8px !important;
  box-shadow: 0 4px 15px var(--accent-glow);
}

/* 弹窗 */
.rss-dialog :deep(.el-dialog) {
  background: var(--bg-card-solid) !important;
  border: 1px solid var(--border);
}
.rss-dialog :deep(.el-dialog__title) { color: var(--text-primary); }
.rss-dialog :deep(.el-dialog__body) { padding-top: 16px; }
.rss-dialog :deep(.el-input__wrapper) {
  background: var(--bg-glass); border: 1px solid var(--border); box-shadow: none;
}
.rss-dialog :deep(.el-input__inner) { color: var(--text-primary); }
.rss-dialog :deep(.el-form-item__label) { color: var(--text-secondary); }

/* 分页 */
:deep(.el-pagination) {
  --el-pagination-bg-color: transparent;
  --el-pagination-text-color: var(--text-secondary);
  --el-pagination-button-bg-color: var(--bg-glass);
}
:deep(.el-pagination .is-active) { color: var(--accent); }
</style>
