<template>
  <div class="cyber-home" :class="{ 'sidebar-open': sidebarOpen }">
    <!-- 左侧导航栏 -->
    <aside class="app-sidebar" :class="{ open: sidebarOpen }">
      <div class="sidebar-brand">
        <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z" /></svg>
        <span class="brand-text">CyberWatch</span>
      </div>
      <nav class="side-nav">
        <a class="side-link" @click="goPage('/')">
          <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M3 9l9-7 9 7v11a2 2 0 01-2 2H5a2 2 0 01-2-2z"/><polyline points="9 22 9 12 15 12 15 22"/></svg>
          <span>首页</span>
        </a>
        <a class="side-link active">
          <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M12 2a10 10 0 00-10 10c0 4.42 2.87 8.17 6.84 9.5.5.08.66-.23.66-.5v-1.69c-2.77.6-3.36-1.34-3.36-1.34-.46-1.16-1.11-1.47-1.11-1.47-.91-.62.07-.6.07-.6 1 .07 1.53 1.03 1.53 1.03.87 1.52 2.34 1.07 2.91.83.09-.65.35-1.09.63-1.34-2.22-.25-4.55-1.11-4.55-4.92 0-1.11.38-2 1.03-2.71-.1-.25-.45-1.29.1-2.64 0 0 .84-.27 2.75 1.02.79-.22 1.65-.33 2.5-.33.85 0 1.71.11 2.5.33 1.91-1.29 2.75-1.02 2.75-1.02.55 1.35.2 2.39.1 2.64.65.71 1.03 1.6 1.03 2.71 0 3.82-2.34 4.66-4.57 4.91.36.31.69.92.69 1.85V21c0 .27.16.59.67.5C19.14 20.16 22 16.42 22 12A10 10 0 0012 2z"/></svg>
          <span>AI 资讯</span>
        </a>
        <a class="side-link" @click="goPage('/daily')">
          <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><rect x="3" y="4" width="18" height="18" rx="2" ry="2"/><line x1="16" y1="2" x2="16" y2="6"/><line x1="8" y1="2" x2="8" y2="6"/><line x1="3" y1="10" x2="21" y2="10"/></svg>
          <span>日报</span>
        </a>
        <a class="side-link" @click="goPage('/admin')">
          <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><circle cx="12" cy="12" r="3"/><path d="M19.4 15a1.65 1.65 0 00.33 1.82l.06.06a2 2 0 010 2.83 2 2 0 01-2.83 0l-.06-.06a1.65 1.65 0 00-1.82-.33 1.65 1.65 0 00-1 1.51V21a2 2 0 01-2 2 2 2 0 01-2-2v-.09A1.65 1.65 0 009 19.4a1.65 1.65 0 00-1.82.33l-.06.06a2 2 0 01-2.83 0 2 2 0 010-2.83l.06-.06A1.65 1.65 0 004.68 15a1.65 1.65 0 00-1.51-1H3a2 2 0 01-2-2 2 2 0 012-2h.09A1.65 1.65 0 004.6 9a1.65 1.65 0 00-.33-1.82l-.06-.06a2 2 0 010-2.83 2 2 0 012.83 0l.06.06A1.65 1.65 0 009 4.68a1.65 1.65 0 001-1.51V3a2 2 0 012-2 2 2 0 012 2v.09a1.65 1.65 0 001 1.51 1.65 1.65 0 001.82-.33l.06-.06a2 2 0 012.83 0 2 2 0 010 2.83l-.06.06A1.65 1.65 0 0019.4 9a1.65 1.65 0 001.51 1H21a2 2 0 012 2 2 2 0 01-2 2h-.09a1.65 1.65 0 00-1.51 1z"/></svg>
          <span>管理面板</span>
        </a>
        <a class="side-link" @click="goPage('/user')">
          <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M20 21v-2a4 4 0 00-4-4H8a4 4 0 00-4 4v2"/><circle cx="12" cy="7" r="4"/></svg>
          <span>个人中心</span>
        </a>
      </nav>
      <div class="sidebar-scroll">
        <div class="sidebar-section">
          <div class="sidebar-section-title">
            <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="10"/><polyline points="12 6 12 12 16 14"/></svg>
            今日快报
          </div>
          <div class="today-stats">
            <div class="today-total">
              <span class="today-num">{{ totalCount }}</span>
              <span class="today-label">条 AI 资讯</span>
            </div>
          </div>
        </div>
        <div class="sidebar-section">
          <div class="sidebar-section-title">
            <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M20.59 13.41l-7.17 7.17a2 2 0 01-2.83 0L2 12V2h10l8.59 8.59a2 2 0 010 2.82z"/><line x1="7" y1="7" x2="7.01" y2="7"/></svg>
            热门标签
            <span v-if="params.tag" class="sidebar-tag" @click="clearTag">清除</span>
          </div>
          <div class="sidebar-tags">
            <span v-for="t in tagsList.slice(0, 8)" :key="t.tag" class="sidebar-tag-chip" :class="[tagClass(t.tag), { active: params.tag === t.tag }]" @click="filterByTag(t.tag)">
              {{ t.tag }} <em>{{ t.count }}</em>
            </span>
          </div>
        </div>
        <div v-if="isAdminUser" class="sidebar-section">
          <div class="sidebar-section-title">
            <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><polyline points="22 12 18 12 15 21 9 3 6 12 2 12"/></svg>
            快捷操作
          </div>
          <button class="sidebar-action-btn" :loading="crawlLoading" @click="runCrawl">
            <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="10"/><polyline points="12 6 12 12 16 14"/></svg>
            {{ crawlLoading ? '采集中...' : '采集 IT之家' }}
          </button>
          <p v-if="crawlResult" class="sidebar-result">{{ crawlResult }}</p>
        </div>
      </div>
      <div class="sidebar-footer">
        <button class="side-link theme-btn" @click="toggleTheme">
          <svg v-if="theme === 'dark'" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><circle cx="12" cy="12" r="5"/><line x1="12" y1="1" x2="12" y2="3"/><line x1="12" y1="21" x2="12" y2="23"/><line x1="4.22" y1="4.22" x2="5.64" y2="5.64"/><line x1="18.36" y1="18.36" x2="19.78" y2="19.78"/><line x1="1" y1="12" x2="3" y2="12"/><line x1="21" y1="12" x2="23" y2="12"/><line x1="4.22" y1="19.78" x2="5.64" y2="18.36"/><line x1="18.36" y1="5.64" x2="19.78" y2="4.22"/></svg>
          <svg v-else width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M21 12.79A9 9 0 1111.21 3 7 7 0 0021 12.79z"/></svg>
          <span>{{ theme === 'dark' ? '浅色模式' : '深色模式' }}</span>
        </button>
      </div>
    </aside>

    <div class="mobile-bar">
      <button class="hamburger" @click="sidebarOpen = !sidebarOpen">
        <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><line x1="3" y1="6" x2="21" y2="6"/><line x1="3" y1="12" x2="21" y2="12"/><line x1="3" y1="18" x2="21" y2="18"/></svg>
      </button>
      <span class="mobile-brand">AI 资讯</span>
    </div>

    <div class="main-wrapper">
      <div class="content-area">
        <header class="content-header">
          <div class="header-title-row">
            <h1 class="page-title">AI 资讯</h1>
            <span class="page-subtitle">IT之家 AI 相关资讯聚合</span>
          </div>
          <div class="filter-bar">
            <div class="filter-extra">
              <el-input v-model="params.keyword" :prefix-icon="Search" placeholder="搜索标题/摘要…" clearable size="default" class="filter-search" @input="onSearchInput" @clear="onSearchClear" />
              <el-date-picker v-model="dateRange" type="daterange" range-separator="至" start-placeholder="开始" end-placeholder="结束" value-format="YYYY-MM-DD" size="default" class="filter-date" @change="handleDateChange" />
            </div>
          </div>
        </header>

        <div v-if="loading" class="timeline-skeleton">
          <div v-for="n in 4" :key="'sk-'+n" class="sk-row">
            <div class="sk-time"><el-skeleton-item variant="text" style="width:40px;height:14px;" /></div>
            <div class="sk-card"><el-skeleton :rows="2" animated /></div>
          </div>
        </div>

        <section v-else-if="newsList.length" class="timeline">
          <div v-for="group in groupedNews" :key="group.date" class="timeline-day">
            <div class="timeline-day-head" @click="toggleDay(group.date)">
              <span class="timeline-date">{{ formatGroupDate(group.date) }}</span>
              <span class="timeline-count">{{ group.items.length }} 条</span>
              <svg :class="{ collapsed: collapsedDays[group.date] }" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><polyline points="6 9 12 15 18 9"/></svg>
            </div>
            <TransitionGroup v-if="!collapsedDays[group.date]" name="card-stagger" tag="div" class="timeline-day-items" appear>
              <div v-for="(item, idx) in group.items" :key="item.id" class="timeline-item" :style="{ '--i': idx }">
                <div class="timeline-time">{{ formatItemTime(item.publish_time) }}</div>
                <div class="timeline-rail"><span class="timeline-dot" :class="dotClass(item)"></span></div>
                <div class="timeline-card" @click="openDetail(item)">
                  <div class="card-head">
                    <span class="card-source">{{ item.source }}</span>
                    <span v-if="item.cves?.length" class="card-cve">{{ item.cves.length }} CVE</span>
                    <button class="card-bookmark" @click.stop="toggleBookmark(item)" :title="item.bookmarked ? '取消收藏' : '收藏'">
                      <svg v-if="item.bookmarked" width="14" height="14" viewBox="0 0 24 24" fill="#f59e0b" stroke="#f59e0b" stroke-width="2"><polygon points="12 2 15.09 8.26 22 9.27 17 14.14 18.18 21.02 12 17.77 5.82 21.02 7 14.14 2 9.27 8.91 8.26 12 2"/></svg>
                      <svg v-else width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><polygon points="12 2 15.09 8.26 22 9.27 17 14.14 18.18 21.02 12 17.77 5.82 21.02 7 14.14 2 9.27 8.91 8.26 12 2"/></svg>
                    </button>
                  </div>
                  <h3 class="card-title" v-html="item.title"></h3>
                  <p class="card-summary" v-html="item.summary"></p>
                  <div v-if="item.tags?.length" class="card-tags">
                    <span v-for="tag in item.tags.slice(0, 4)" :key="tag" class="tag-chip" :class="tagClass(tag)">{{ tag }}</span>
                  </div>
                </div>
              </div>
            </TransitionGroup>
          </div>
        </section>

        <div v-else class="empty-state">
          <svg width="48" height="48" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M13 2H6a2 2 0 00-2 2v16a2 2 0 002 2h12a2 2 0 002-2V9z"/><polyline points="13 2 13 9 20 9"/></svg>
          <p>暂无 AI 资讯</p>
        </div>

        <div v-if="total > 0" class="pagination-bar">
          <el-pagination background layout="total, prev, pager, next, jumper" :total="total" :page-size="params.size" :current-page="params.page" @current-change="handlePageChange" />
        </div>
      </div>

      <aside class="stats-panel">
        <div class="stats-card overview-card">
          <div class="stats-card-header">
            <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M18 20V10"/><path d="M12 20V4"/><path d="M6 20v-6"/></svg>
            <span>数据总览</span>
          </div>
          <div class="overview-grid">
            <div class="overview-item"><span class="overview-value">{{ totalCount }}</span><span class="overview-label">资讯总量</span></div>
            <div class="overview-item"><span class="overview-value">{{ tagsList.length }}</span><span class="overview-label">标签分类</span></div>
          </div>
        </div>
        <div class="stats-card chart-card">
          <div class="stats-card-header">
            <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><polyline points="22 12 18 12 15 21 9 3 6 12 2 12"/></svg>
            <span>近期趋势</span>
          </div>
          <div ref="trendChartRef" class="chart-container"></div>
        </div>
        <div class="stats-card">
          <div class="stats-card-header">
            <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M20.59 13.41l-7.17 7.17a2 2 0 01-2.83 0L2 12V2h10l8.59 8.59a2 2 0 010 2.82z"/><line x1="7" y1="7" x2="7.01" y2="7"/></svg>
            <span>标签筛选</span>
          </div>
          <div class="tag-cloud">
            <span v-for="t in tagsList" :key="t.tag" class="cloud-tag" :class="[tagClass(t.tag), { active: params.tag === t.tag }]" @click="filterByTag(t.tag)">{{ t.tag }}<em>{{ t.count }}</em></span>
          </div>
        </div>
      </aside>
    </div>

    <!-- 详情弹窗 -->
    <el-dialog v-model="detailVisible" :title="null" width="640px" class="detail-dialog" :show-close="false" destroy-on-close>
      <template v-if="detailItem">
        <div class="detail-header">
          <span class="detail-source">{{ detailItem.source }}</span>
          <button class="detail-close" @click="detailVisible = false">
            <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><line x1="18" y1="6" x2="6" y2="18"/><line x1="6" y1="6" x2="18" y2="18"/></svg>
          </button>
        </div>
        <h2 class="detail-title" v-html="detailItem.title"></h2>
        <div class="detail-meta">
          <span class="detail-time">{{ detailItem.publish_time || '' }}</span>
          <div v-if="detailItem.tags?.length" class="detail-tags">
            <span v-for="tag in detailItem.tags" :key="tag" class="tag-chip" :class="tagClass(tag)">{{ tag }}</span>
          </div>
        </div>
        <div class="detail-body"><p v-html="detailItem.summary"></p></div>
      </template>
      <template #footer>
        <el-button type="primary" class="detail-btn" @click="openOriginal">
          <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M18 13v6a2 2 0 01-2 2H5a2 2 0 01-2-2V8a2 2 0 012-2h6"/><polyline points="15 3 21 3 21 9"/><line x1="10" y1="14" x2="21" y2="3"/></svg>
          查看原文
        </el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, reactive, computed, onMounted, onUnmounted, nextTick } from 'vue'
import { useRouter } from 'vue-router'
import { Search } from '@element-plus/icons-vue'
import { ElMessage } from 'element-plus'
import * as echarts from 'echarts'
import api from '@/api'
import { useTheme } from '@/utils/theme'
import dayjs from 'dayjs'
import utc from 'dayjs/plugin/utc'
import tz from 'dayjs/plugin/timezone'
import 'dayjs/locale/zh-cn'
dayjs.extend(utc)
dayjs.extend(tz)
dayjs.tz.setDefault('Asia/Shanghai')
dayjs.locale('zh-cn')

const router = useRouter()
const { theme, toggleTheme } = useTheme()
const sidebarOpen = ref(false)

const loading = ref(true)
const newsList = ref([])
const total = ref(0)
const totalCount = ref(0)
const params = reactive({ page: 1, size: 20, keyword: '', source: 'IT之家', tag: '' })
const dateRange = ref(null)
const tagsList = ref([])
const collapsedDays = ref({})
const trendChartRef = ref(null)
let trendChart = null, resizeObserver = null, debounceTimer = null, refreshTimer = null

const detailVisible = ref(false)
const detailItem = ref(null)

const isAdminUser = computed(() => {
  const u = localStorage.getItem('user')
  if (!u) return false
  try { return JSON.parse(u).role === 'admin' } catch { return false }
})
const crawlLoading = ref(false)
const crawlResult = ref('')
function authH() { const t = localStorage.getItem('token'); return t ? { headers: { Authorization: `Bearer ${t}` } } : {} }

async function runCrawl() {
  crawlLoading.value = true; crawlResult.value = ''
  try {
    const r = await api.post('/api/admin/crawl?source=IT之家', null, authH())
    crawlResult.value = '采集已启动，稍后自动刷新'
    ElMessage.success('IT之家采集已启动')
    setTimeout(() => { fetchNews(); fetchStats() }, 8000)
  } catch (e) { crawlResult.value = '失败'; ElMessage.error(e.response?.data?.detail || '失败') }
  finally { crawlLoading.value = false }
}

const groupedNews = computed(() => {
  const map = {}
  newsList.value.forEach(item => {
    const d = item.publish_time ? dayjs(item.publish_time).format('YYYY-MM-DD') : '未知日期'
    if (!map[d]) map[d] = []
    map[d].push(item)
  })
  return Object.entries(map).sort((a, b) => b[0].localeCompare(a[0])).map(([date, items]) => ({ date, items: items.sort((a, b) => (b.publish_time || '').localeCompare(a.publish_time || '')) }))
})

function formatGroupDate(date) {
  if (date === '未知日期') return date
  const d = dayjs(date)
  const today = dayjs().format('YYYY-MM-DD')
  const yesterday = dayjs().subtract(1, 'day').format('YYYY-MM-DD')
  if (date === today) return '今天 ' + d.format('M月D日')
  if (date === yesterday) return '昨天 ' + d.format('M月D日')
  return d.format('M月D日 ddd')
}
function formatItemTime(t) { return t ? dayjs(t).format('HH:mm') : '--:--' }
function toggleDay(date) { collapsedDays.value[date] = !collapsedDays.value[date] }
function dotClass(item) {
  if (item.cves?.length) return 'dot-danger'
  if (item.tags?.includes('漏洞')) return 'dot-danger'
  if (item.tags?.includes('APT')) return 'dot-purple'
  if (item.tags?.includes('数据泄露')) return 'dot-amber'
  return 'dot-default'
}

// AI 相关关键词
const AI_KEYWORDS = ['AI', '人工智能', '大模型', 'GPT', 'LLM', '机器学习', '深度学习', '神经网络', 'AIGC', '生成式', 'Copilot', 'ChatGPT', 'Claude', 'Gemini', '智能体', 'Agent', '算法', '训练', '推理', 'NLP', '自然语言', '计算机视觉', '自动驾驶', '芯片', 'GPU', 'NPU', '算力']

function isAiRelated(item) {
  const text = `${item.title} ${item.summary || ''}`.toLowerCase()
  return AI_KEYWORDS.some(kw => text.includes(kw.toLowerCase()))
}

async function fetchNews() {
  loading.value = true
  try {
    // 多拉一些数据用于前端过滤 AI 相关内容
    const query = { page: 1, size: 100, source: 'IT之家' }
    if (params.keyword) query.keyword = params.keyword
    if (dateRange.value?.[0]) query.start_date = dateRange.value[0]
    if (dateRange.value?.[1]) query.end_date = dateRange.value[1]
    const res = await api.get('/api/news', { params: query })
    const d = res.data.data
    // 前端过滤 AI 相关资讯
    let filtered = (d.list || []).filter(isAiRelated)
    // 标签筛选
    if (params.tag) {
      filtered = filtered.filter(item => (item.tags || []).includes(params.tag))
    }
    // 按发布时间排序
    filtered.sort((a, b) => (b.publish_time || '').localeCompare(a.publish_time || ''))
    // 前端分页
    total.value = filtered.length
    const start = (params.page - 1) * params.size
    newsList.value = filtered.slice(start, start + params.size)
    totalCount.value = filtered.length
    markBookmarks()
  } catch (e) { console.error(e); ElMessage.error('获取资讯失败') }
  finally { loading.value = false }
}

async function markBookmarks() {
  const token = localStorage.getItem('token')
  if (!token) return
  try {
    const bmRes = await api.get('/api/user/bookmarks', { headers: { Authorization: `Bearer ${token}` } })
    const bmIds = new Set((bmRes.data.data || []).map(b => b.news_id))
    newsList.value.forEach(item => { item.bookmarked = bmIds.has(item.id) })
  } catch {}
}

const trendData = ref([])

async function fetchStats() {
  try {
    const res = await api.get('/api/stats')
    const d = res.data.data || {}
    tagsList.value = (d.tags || []).filter(t => !t.tag.startsWith('情感:'))
    trendData.value = d.trend || []
    await nextTick(); initCharts()
  } catch {}
}

function initCharts() {
  if (trendChartRef.value) {
    trendChart = echarts.init(trendChartRef.value)
    const trend = trendData.value
    trendChart.setOption({
      tooltip: { trigger: 'axis', backgroundColor: 'rgba(19,26,48,0.95)', borderColor: 'rgba(16,185,129,0.3)', textStyle: { color: '#c8d6e5' } },
      grid: { top: 15, right: 15, bottom: 25, left: 40 },
      xAxis: { type: 'category', data: trend.map(t => t.date?.slice(5)), axisLine: { lineStyle: { color: 'rgba(255,255,255,0.08)' } }, axisLabel: { color: '#8892b0', fontSize: 10 } },
      yAxis: { type: 'value', splitLine: { lineStyle: { color: 'rgba(255,255,255,0.04)' } }, axisLabel: { color: '#8892b0' } },
      series: [{ type: 'line', smooth: true, symbol: 'circle', symbolSize: 6, lineStyle: { color: '#10b981', width: 2 }, areaStyle: { color: new echarts.graphic.LinearGradient(0, 0, 0, 1, [{ offset: 0, color: 'rgba(16,185,129,0.3)' }, { offset: 1, color: 'rgba(16,185,129,0.02)' }]) }, itemStyle: { color: '#10b981', borderColor: 'var(--bg-primary)', borderWidth: 2 }, data: trend.map(t => t.count), animationDuration: 1500 }]
    })
  }
}

function handleResize() { trendChart?.resize() }
function onSearchInput() { clearTimeout(debounceTimer); debounceTimer = setTimeout(() => { params.page = 1; fetchNews() }, 400) }
function onSearchClear() { params.keyword = ''; params.page = 1; fetchNews() }
function handleDateChange() { params.page = 1; fetchNews() }
function handlePageChange(page) { params.page = page; fetchNews(); window.scrollTo({ top: 0, behavior: 'smooth' }) }
function openDetail(item) { detailItem.value = item; detailVisible.value = true; recordHistory(item.id) }
function openOriginal() { if (detailItem.value?.url) window.open(detailItem.value.url, '_blank') }
function goPage(path) { router.push(path); sidebarOpen.value = false }
function filterByTag(tag) { params.tag = params.tag === tag ? '' : tag; params.page = 1; fetchNews() }
function clearTag() { params.tag = ''; params.page = 1; fetchNews() }

async function recordHistory(newsId) {
  const token = localStorage.getItem('token')
  if (!token) return
  try { await api.post(`/api/user/history/${newsId}`, null, { headers: { Authorization: `Bearer ${token}` } }) } catch {}
}

async function toggleBookmark(item) {
  const token = localStorage.getItem('token')
  if (!token) return ElMessage.warning('请先登录')
  const h = { headers: { Authorization: `Bearer ${token}` } }
  try {
    if (item.bookmarked) { await api.delete(`/api/user/bookmarks/${item.id}`, h); item.bookmarked = false; ElMessage.success('已取消收藏') }
    else { await api.post(`/api/user/bookmarks/${item.id}`, {}, h); item.bookmarked = true; ElMessage.success('收藏成功') }
  } catch { ElMessage.error('操作失败') }
}

function tagClass(tag) {
  const map = { '漏洞': 'tag-vuln', '数据泄露': 'tag-breach', 'APT': 'tag-apt', '勒索软件': 'tag-ransom', 'Web安全': 'tag-web', '网络攻击': 'tag-attack', '密码学': 'tag-crypto', '移动安全': 'tag-mobile',
    '成功': 'tag-positive', '突破': 'tag-positive', '修复': 'tag-positive', '防御': 'tag-positive', '升级': 'tag-positive', '保护': 'tag-positive', '安全': 'tag-positive',
    '攻击': 'tag-negative', '泄露': 'tag-negative', '勒索': 'tag-negative', '入侵': 'tag-negative', '后门': 'tag-negative', '木马': 'tag-negative', '钓鱼': 'tag-negative'
  }
  return map[tag] || 'tag-default'
}

onMounted(() => { fetchNews(); fetchStats(); refreshTimer = setInterval(() => { fetchNews() }, 180000) })
onUnmounted(() => { clearTimeout(debounceTimer); clearInterval(refreshTimer); trendChart?.dispose(); resizeObserver?.disconnect() })
</script>

<style scoped>
/* 复用 Home.vue 的样式 */
.cyber-home { --sidebar-w: 200px; --stats-w: 320px; min-height: 100vh; background: transparent; font-family: 'Inter', 'SF Pro Display', -apple-system, sans-serif; }
.app-sidebar { position: fixed; top: 56px; left: 0; width: var(--sidebar-w); height: calc(100vh - 56px); background: var(--bg-card-solid); border-right: 1px solid var(--border); display: flex; flex-direction: column; z-index: 150; overflow-y: auto; transition: transform 0.3s ease; }
.sidebar-brand { display: flex; align-items: center; gap: 10px; padding: 20px 18px 16px; color: var(--accent); border-bottom: 1px solid var(--border); }
.sidebar-brand svg { flex-shrink: 0; }
.brand-text { font-size: 16px; font-weight: 700; background: var(--gradient-accent); -webkit-background-clip: text; -webkit-text-fill-color: transparent; background-clip: text; }
.side-nav { padding: 10px 8px; display: flex; flex-direction: column; gap: 2px; }
.side-link { display: flex; align-items: center; gap: 10px; padding: 10px 12px; border-radius: 10px; color: var(--text-secondary); font-size: 13.5px; cursor: pointer; transition: all 0.2s; text-decoration: none; border: none; background: none; width: 100%; text-align: left; }
.side-link:hover { color: var(--text-primary); background: var(--accent-dim); }
.side-link.active { color: var(--accent); background: var(--accent-dim); }
.sidebar-scroll { flex: 1; overflow-y: auto; padding: 8px 0; border-top: 1px solid var(--border); }
.sidebar-section { padding: 10px 12px 6px; }
.sidebar-section-title { display: flex; align-items: center; gap: 6px; font-size: 11.5px; font-weight: 600; color: var(--text-dim); text-transform: uppercase; letter-spacing: 0.05em; margin-bottom: 8px; }
.sidebar-section-title svg { color: var(--accent); opacity: 0.7; }
.sidebar-tag { margin-left: auto; font-size: 10.5px; color: var(--accent); cursor: pointer; }
.sidebar-tag:hover { text-decoration: underline; }
.today-total { display: flex; align-items: baseline; gap: 6px; margin-bottom: 8px; padding: 0 4px; }
.today-num { font-size: 26px; font-weight: 800; background: var(--gradient-accent); -webkit-background-clip: text; -webkit-text-fill-color: transparent; background-clip: text; }
.today-label { font-size: 12px; color: var(--text-dim); }
.sidebar-tags { display: flex; flex-wrap: wrap; gap: 5px; }
.sidebar-tag-chip { display: inline-flex; align-items: center; gap: 3px; padding: 3px 8px; border-radius: 12px; font-size: 11px; cursor: pointer; transition: all 0.2s; border: 1px solid transparent; }
.sidebar-tag-chip em { font-style: normal; font-size: 9.5px; opacity: 0.6; }
.sidebar-tag-chip:hover { transform: translateY(-1px); }
.sidebar-tag-chip.active { border-color: currentColor; box-shadow: 0 0 10px rgba(16,185,129,0.15); }
.sidebar-tag-chip.tag-vuln { background: rgba(239,68,68,0.1); color: #f87171; }
.sidebar-tag-chip.tag-breach { background: rgba(245,158,11,0.1); color: #fbbf24; }
.sidebar-tag-chip.tag-apt { background: rgba(168,85,247,0.1); color: #c084fc; }
.sidebar-tag-chip.tag-ransom { background: rgba(236,72,153,0.1); color: #f472b6; }
.sidebar-tag-chip.tag-web { background: rgba(6,182,212,0.1); color: #22d3ee; }
.sidebar-tag-chip.tag-attack { background: rgba(239,68,68,0.1); color: #f87171; }
.sidebar-tag-chip.tag-crypto { background: rgba(16,185,129,0.1); color: #34d399; }
.sidebar-tag-chip.tag-default { background: rgba(255,255,255,0.04); color: #8892b0; }
.sidebar-action-btn { display: flex; align-items: center; gap: 6px; width: 100%; padding: 8px 12px; border: none; border-radius: 8px; background: var(--gradient-accent); color: #fff; font-size: 12.5px; font-weight: 600; cursor: pointer; transition: all 0.3s; box-shadow: 0 2px 10px var(--accent-glow); }
.sidebar-action-btn:hover { transform: translateY(-1px); box-shadow: 0 4px 15px var(--accent-glow); }
.sidebar-result { font-size: 11px; color: var(--accent); margin: 6px 0 0; padding: 0 4px; }
.sidebar-footer { padding: 8px; border-top: 1px solid var(--border); }
.theme-btn svg { color: var(--amber); }
.main-wrapper { margin-left: var(--sidebar-w); display: grid; grid-template-columns: 1fr var(--stats-w); gap: 20px; padding: 0 24px 40px; min-height: calc(100vh - 56px); }
.mobile-bar { display: none; }
.content-area { min-width: 0; padding-top: 20px; }
.content-header { margin-bottom: 24px; }
.header-title-row { display: flex; align-items: baseline; gap: 12px; margin-bottom: 16px; }
.page-title { font-size: 22px; font-weight: 700; color: var(--text-primary); margin: 0; }
.page-subtitle { font-size: 13px; color: var(--text-dim); }
.filter-bar { display: flex; flex-wrap: wrap; gap: 10px; align-items: center; }
.segmented { display: inline-flex; background: var(--bg-glass); border: 1px solid var(--border); border-radius: 10px; padding: 3px; gap: 2px; }
.seg-item { padding: 6px 14px; border: none; border-radius: 8px; background: transparent; color: var(--text-secondary); font-size: 12.5px; cursor: pointer; transition: all 0.2s; white-space: nowrap; }
.seg-item:hover { color: var(--text-primary); }
.seg-item.active { background: var(--accent-dim); color: var(--accent); font-weight: 600; }
.filter-extra { display: flex; gap: 10px; align-items: center; margin-left: auto; }
.filter-search { width: 180px; }
.filter-search :deep(.el-input__wrapper) { background: var(--bg-glass); border: 1px solid var(--border); box-shadow: none; border-radius: 8px; }
.filter-search :deep(.el-input__inner) { color: var(--text-primary); }
.filter-date { width: 240px; }
.filter-date :deep(.el-range-input) { color: var(--text-primary); background: transparent; }
.filter-date :deep(.el-range-separator) { color: var(--text-dim); }
.timeline-skeleton { display: flex; flex-direction: column; gap: 16px; }
.sk-row { display: flex; gap: 14px; align-items: flex-start; }
.sk-time { width: 40px; padding-top: 4px; }
.sk-card { flex: 1; background: var(--bg-card); border: 1px solid var(--border); border-radius: 12px; padding: 16px; }
.timeline-day { margin-bottom: 8px; }
.timeline-day-head { display: flex; align-items: center; gap: 10px; padding: 10px 4px; cursor: pointer; user-select: none; transition: color 0.2s; }
.timeline-day-head:hover { color: var(--accent); }
.timeline-date { font-size: 14px; font-weight: 600; color: var(--text-primary); }
.timeline-count { font-size: 12px; color: var(--text-dim); }
.timeline-day-head svg { color: var(--text-dim); transition: transform 0.3s; }
.timeline-day-head svg.collapsed { transform: rotate(-90deg); }
.timeline-day-items { display: flex; flex-direction: column; }
.timeline-item { display: grid; grid-template-columns: 48px 20px 1fr; gap: 0; align-items: start; }
.timeline-time { font-size: 12px; color: var(--text-dim); text-align: right; padding-top: 16px; font-family: 'SF Mono', monospace; }
.timeline-rail { display: flex; flex-direction: column; align-items: center; position: relative; min-height: 100%; }
.timeline-rail::before { content: ''; position: absolute; top: 0; bottom: 0; width: 2px; background: var(--border); }
.timeline-dot { position: relative; z-index: 1; width: 10px; height: 10px; border-radius: 50%; margin-top: 18px; border: 2px solid var(--bg-primary); }
.dot-default { background: var(--accent); }
.dot-danger { background: #ef4444; }
.dot-purple { background: #a855f7; }
.dot-amber { background: #f59e0b; }
.timeline-card { margin: 8px 0 8px 12px; padding: 16px 18px; background: var(--bg-card); backdrop-filter: blur(12px); border: 1px solid var(--border); border-radius: 12px; cursor: pointer; transition: all 0.3s ease; }
.timeline-card:hover { border-color: var(--border-hover); box-shadow: 0 4px 20px rgba(0,0,0,0.2), 0 0 30px rgba(16,185,129,0.05); transform: translateX(4px); }
.card-head { display: flex; align-items: center; gap: 8px; margin-bottom: 8px; }
.card-source { font-size: 11.5px; font-weight: 600; color: var(--accent); background: var(--accent-dim); padding: 2px 8px; border-radius: 10px; }
.card-cve { font-size: 11px; color: #f87171; background: rgba(239,68,68,0.1); padding: 2px 8px; border-radius: 10px; font-weight: 500; }
.card-bookmark { margin-left: auto; background: none; border: none; cursor: pointer; padding: 4px; opacity: 0.4; transition: all 0.3s; display: flex; }
.card-bookmark:hover { opacity: 1; transform: scale(1.2); }
.timeline-card:hover .card-bookmark { opacity: 0.7; }
.card-title { font-size: 15px; font-weight: 600; line-height: 1.55; color: var(--text-primary); margin: 0 0 8px; display: -webkit-box; -webkit-line-clamp: 2; -webkit-box-orient: vertical; overflow: hidden; transition: color 0.3s; }
.timeline-card:hover .card-title { color: var(--text-primary); }
.card-title :deep(mark), .card-summary :deep(mark) { background: linear-gradient(135deg, rgba(16,185,129,0.2), rgba(6,182,212,0.15)); color: #6ee7b7; padding: 1px 5px; border-radius: 4px; font-style: normal; animation: markBreathe 2.5s ease-in-out infinite; }
.card-summary { font-size: 13px; line-height: 1.7; color: var(--text-secondary); margin: 0 0 10px; display: -webkit-box; -webkit-line-clamp: 2; -webkit-box-orient: vertical; overflow: hidden; }
.card-tags { display: flex; flex-wrap: wrap; gap: 5px; }
.tag-chip { display: inline-block; padding: 2px 8px; border-radius: 12px; font-size: 11px; font-weight: 500; }
.tag-vuln { background: rgba(239,68,68,0.12); color: #f87171; }
.tag-breach { background: rgba(245,158,11,0.12); color: #fbbf24; }
.tag-apt { background: rgba(168,85,247,0.12); color: #c084fc; }
.tag-ransom { background: rgba(236,72,153,0.12); color: #f472b6; }
.tag-web { background: rgba(6,182,212,0.12); color: #22d3ee; }
.tag-attack { background: rgba(239,68,68,0.12); color: #f87171; }
.tag-crypto { background: rgba(16,185,129,0.12); color: #34d399; }
.tag-positive { background: rgba(16,185,129,0.12); color: #34d399; }
.tag-negative { background: rgba(239,68,68,0.12); color: #f87171; }
.tag-default { background: rgba(255,255,255,0.06); color: #8892b0; }
.card-stagger-enter-active { animation: cardEnter 0.5s cubic-bezier(0.25, 0.46, 0.45, 0.94) both; animation-delay: calc(var(--i, 0) * 0.06s); }
.card-stagger-leave-active { animation: cardLeave 0.3s cubic-bezier(0.25, 0.46, 0.45, 0.94) both; }
.card-stagger-move { transition: transform 0.45s cubic-bezier(0.25, 0.46, 0.45, 0.94); }
@keyframes cardEnter { from { opacity: 0; transform: translateY(20px) scale(0.97); } to { opacity: 1; transform: translateY(0) scale(1); } }
@keyframes cardLeave { to { opacity: 0; transform: translateY(-10px) scale(0.97); } }
@keyframes markBreathe { 0%, 100% { box-shadow: 0 0 6px rgba(16,185,129,0.1); } 50% { box-shadow: 0 0 14px rgba(16,185,129,0.25); } }
.empty-state { text-align: center; padding: 80px 24px; color: var(--text-dim); }
.empty-state svg { opacity: 0.3; margin-bottom: 16px; }
.empty-state p { font-size: 15px; color: var(--text-secondary); }
.pagination-bar { display: flex; justify-content: center; padding: 24px 0 8px; }
.pagination-bar :deep(.el-pagination) { --el-pagination-bg-color: transparent; --el-pagination-hover-color: var(--accent); }
.pagination-bar :deep(.el-pager li) { background: rgba(255,255,255,0.04); color: var(--text-secondary); border: 1px solid var(--border); border-radius: 8px; }
.pagination-bar :deep(.el-pager li:hover) { color: var(--accent); border-color: var(--accent); }
.pagination-bar :deep(.el-pager li.is-active) { background: linear-gradient(135deg, var(--accent), var(--blue)); color: #fff; border-color: transparent; }
.stats-panel { display: flex; flex-direction: column; gap: 14px; position: sticky; top: 70px; padding-top: 20px; }
.stats-card { background: var(--bg-card); backdrop-filter: blur(16px); border: 1px solid var(--border); border-radius: 12px; padding: 16px; transition: all 0.35s; }
.stats-card:hover { border-color: rgba(16,185,129,0.2); }
.stats-card-header { display: flex; align-items: center; gap: 8px; font-size: 13px; font-weight: 600; color: var(--text-primary); margin-bottom: 12px; padding-bottom: 10px; border-bottom: 1px solid var(--border); }
.stats-card-header svg { color: var(--accent); opacity: 0.8; }
.overview-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 10px; }
.overview-item { text-align: center; padding: 12px 10px; border-radius: 10px; background: rgba(255,255,255,0.02); border: 1px solid var(--border); }
.overview-item:hover { border-color: var(--accent); background: var(--accent-dim); }
.overview-value { display: block; font-size: 24px; font-weight: 700; background: var(--gradient-accent); -webkit-background-clip: text; -webkit-text-fill-color: transparent; background-clip: text; margin-bottom: 2px; }
.overview-label { font-size: 11px; color: var(--text-dim); }
.chart-container { width: 100%; height: 220px; }
.tag-cloud { display: flex; flex-wrap: wrap; gap: 6px; }
.cloud-tag { display: inline-flex; align-items: center; gap: 3px; padding: 3px 10px; border-radius: 14px; font-size: 11px; cursor: pointer; transition: all 0.3s; border: 1px solid transparent; }
.cloud-tag em { font-style: normal; font-size: 10px; opacity: 0.6; }
.cloud-tag:hover { transform: translateY(-1px); }
.cloud-tag.active { border-color: currentColor; box-shadow: 0 0 12px rgba(16,185,129,0.2); }
.cloud-tag.tag-vuln { background: rgba(239,68,68,0.1); color: #f87171; }
.cloud-tag.tag-breach { background: rgba(245,158,11,0.1); color: #fbbf24; }
.cloud-tag.tag-apt { background: rgba(168,85,247,0.1); color: #c084fc; }
.cloud-tag.tag-ransom { background: rgba(236,72,153,0.1); color: #f472b6; }
.cloud-tag.tag-web { background: rgba(6,182,212,0.1); color: #22d3ee; }
.cloud-tag.tag-attack { background: rgba(239,68,68,0.1); color: #f87171; }
.cloud-tag.tag-crypto { background: rgba(16,185,129,0.1); color: #34d399; }
.cloud-tag.tag-default { background: rgba(255,255,255,0.04); color: #8892b0; }
.detail-dialog :deep(.el-dialog) { background: var(--bg-card-solid) !important; border: 1px solid var(--border); border-radius: 16px; box-shadow: 0 20px 60px rgba(0,0,0,0.5); }
.detail-dialog :deep(.el-dialog__body) { padding: 0; }
.detail-dialog :deep(.el-dialog__footer) { padding: 0 24px 20px; }
.detail-header { display: flex; align-items: center; gap: 8px; padding: 20px 24px 0; }
.detail-source { font-size: 12px; font-weight: 600; color: var(--accent); background: var(--accent-dim); padding: 3px 10px; border-radius: 12px; }
.detail-close { margin-left: auto; background: none; border: none; color: var(--text-dim); cursor: pointer; padding: 4px; border-radius: 6px; transition: all 0.2s; }
.detail-close:hover { color: var(--text-primary); background: var(--accent-dim); }
.detail-title { font-size: 20px; font-weight: 700; color: var(--text-primary); line-height: 1.5; margin: 12px 24px 0; }
.detail-meta { display: flex; align-items: center; gap: 10px; padding: 10px 24px 0; flex-wrap: wrap; }
.detail-time { font-size: 12px; color: var(--text-dim); font-family: 'SF Mono', monospace; }
.detail-tags { display: flex; gap: 5px; flex-wrap: wrap; }
.detail-body { padding: 16px 24px; max-height: 50vh; overflow-y: auto; }
.detail-body p { font-size: 14px; line-height: 1.8; color: var(--text-secondary); margin: 0; word-break: break-word; }
.detail-btn { background: var(--gradient-accent) !important; border: none !important; border-radius: 10px !important; font-weight: 600 !important; box-shadow: 0 4px 15px var(--accent-glow); display: inline-flex; align-items: center; gap: 6px; }
.detail-btn:hover { transform: translateY(-1px); box-shadow: 0 6px 20px var(--accent-glow) !important; }
@media (max-width: 1100px) { .main-wrapper { grid-template-columns: 1fr; } .stats-panel { position: static; display: grid; grid-template-columns: 1fr 1fr; gap: 12px; } .stats-panel .stats-card:first-child { grid-column: 1 / -1; } }
@media (max-width: 900px) { :root { --sidebar-w: 0px; } .app-sidebar { transform: translateX(-100%); } .app-sidebar.open { transform: translateX(0); width: 220px; } .main-wrapper { margin-left: 0; padding: 0 14px 30px; } .mobile-bar { display: flex; align-items: center; gap: 12px; padding: 10px 14px; background: var(--bg-card-solid); border-bottom: 1px solid var(--border); position: sticky; top: 56px; z-index: 140; } .hamburger { background: none; border: none; color: var(--text-primary); cursor: pointer; padding: 4px; } .mobile-brand { font-size: 15px; font-weight: 700; background: var(--gradient-accent); -webkit-background-clip: text; -webkit-text-fill-color: transparent; background-clip: text; } .content-area { padding-top: 12px; } .stats-panel { grid-template-columns: 1fr; } }
@media (max-width: 640px) { .filter-bar { flex-direction: column; align-items: stretch; } .filter-extra { margin-left: 0; flex-direction: column; } .filter-search, .filter-date { width: 100%; } .segmented { overflow-x: auto; -webkit-overflow-scrolling: touch; } .header-title-row { flex-direction: column; gap: 4px; } .timeline-item { grid-template-columns: 38px 16px 1fr; } .timeline-time { font-size: 11px; } }
</style>
