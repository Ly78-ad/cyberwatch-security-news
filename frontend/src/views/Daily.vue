<template>
  <div class="daily-page">
    <div class="daily-layout">
      <!-- 左侧导航 -->
      <aside class="daily-side">
        <div class="daily-side-nav">
          <a class="daily-side-latest" :class="{ active: !selectedDate }" @click="goLatest">
            <span class="latest-label">最新一期</span>
            <span class="latest-date">{{ latestDate || '--' }}</span>
          </a>
          <div class="daily-side-months">
            <details v-for="month in archive" :key="month.month" open class="month-group">
              <summary class="month-head">
                <span class="month-label">{{ formatMonth(month.month) }}</span>
                <span class="month-count">{{ month.days.length }} 天</span>
              </summary>
              <ul class="day-list">
                <li v-for="day in month.days" :key="day.date">
                  <a class="day-link" :class="{ active: selectedDate === day.date }" @click="goDate(day.date)">
                    <span class="day-num">{{ parseInt(day.date.split('-')[2]) }} 日</span>
                    <span class="day-brief" v-if="day.topTitle">{{ day.topTitle }}</span>
                    <span class="day-count">{{ day.count }} 条</span>
                  </a>
                </li>
              </ul>
            </details>
          </div>
          <div v-if="archive.length" class="daily-side-footer">
            <a class="archive-link" @click="showAllArchive = !showAllArchive">
              {{ showAllArchive ? '← 收起' : '全部日报 →' }}
            </a>
          </div>
        </div>
      </aside>

      <!-- 中间内容 -->
      <div class="daily-main">
        <main class="daily-content">
          <!-- 加载中 -->
          <div v-if="loading" class="daily-loading"><el-skeleton :rows="8" animated /></div>

          <!-- ── 最新一期视图 ── -->
          <template v-else-if="dailyData && !showAllArchive">
            <div class="vol-bar">
              <span class="vol-line"></span>
              <span class="vol-text">VOL.{{ dailyData.date }}</span>
              <span class="vol-sep">·</span>
              <span class="vol-text">{{ dailyData.total }} STORIES</span>
              <span class="vol-sep">·</span>
              <span class="vol-text">CYBERWATCH DAILY</span>
            </div>

            <header class="daily-masthead">
              <h1 class="masthead-title"><span class="masthead-brand">CyberWatch</span> 日报</h1>
              <div class="masthead-date">{{ formatChineseDate(dailyData.date) }}</div>
            </header>

            <div v-if="dailyData.sections.length === 0" class="daily-empty"><p>该日期暂无资讯数据</p></div>

            <section v-for="(section, idx) in dailyData.sections" :key="section.tag" class="daily-section">
              <div class="section-header">
                <span class="section-idx">{{ String(idx + 1).padStart(2, '0') }}</span>
                <h2 class="section-title">{{ section.tag }}</h2>
                <span class="section-en">{{ sectionEnglish(section.tag) }}</span>
                <span class="section-count">{{ section.count }} 篇</span>
              </div>
              <div class="section-articles">
                <article v-for="item in section.items" :key="item.id" class="daily-article" @click="openDetail(item)">
                  <h3 class="article-title">{{ item.title }}</h3>
                  <div class="article-meta">
                    <span class="article-source">{{ item.source }}</span>
                    <span v-for="tag in (item.tags || []).slice(0, 3)" :key="tag" class="article-tag" :class="tagClass(tag)">{{ tag }}</span>
                  </div>
                  <p class="article-summary">{{ item.summary }}</p>
                </article>
              </div>
            </section>
          </template>

          <!-- ── 全部日报归档视图 ── -->
          <template v-else-if="showAllArchive">
            <header class="archive-masthead">
              <h1 class="archive-title">CyberWatch 日报 · 历史</h1>
              <p class="archive-sub">DAILY · ARCHIVE</p>
            </header>
            <div class="archive-list">
              <div v-for="month in archive" :key="'a-'+month.month" class="archive-month">
                <h3 class="archive-month-title">{{ formatMonth(month.month) }}</h3>
                <div v-for="day in month.days" :key="day.date" class="archive-row" @click="goDate(day.date)">
                  <span class="archive-date">{{ formatArchiveDate(day.date) }}</span>
                  <span class="archive-headline" v-if="day.topTitle">{{ day.topTitle }}</span>
                  <span class="archive-headline" v-else>暂无标题</span>
                  <span class="archive-count">{{ day.count }} 事件</span>
                </div>
              </div>
            </div>
          </template>

          <div v-else class="daily-empty"><p>暂无日报数据</p></div>
        </main>

        <!-- ── 右侧统计面板 ── -->
        <aside v-if="dailyData && !showAllArchive && dailyData.sections.length" class="daily-stats">
          <div class="stat-card">
            <div class="stat-header">
              <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M18 20V10"/><path d="M12 20V4"/><path d="M6 20v-6"/></svg>
              <span>本期概览</span>
            </div>
            <div class="stat-row"><span class="stat-label">资讯总数</span><span class="stat-val">{{ dailyData.total }}</span></div>
            <div class="stat-row"><span class="stat-label">专题分类</span><span class="stat-val">{{ dailyData.sections.length }}</span></div>
          </div>

          <div class="stat-card">
            <div class="stat-header">
              <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="3" y="3" width="18" height="18" rx="2"/><path d="M3 9h18"/></svg>
              <span>来源分布</span>
            </div>
            <div v-for="s in dailySources" :key="s.name" class="stat-bar-row">
              <span class="stat-bar-name">{{ s.name }}</span>
              <div class="stat-bar-track"><div class="stat-bar-fill" :style="{ width: s.pct + '%', background: s.color }"></div></div>
              <span class="stat-bar-num">{{ s.count }}</span>
            </div>
          </div>

          <div class="stat-card">
            <div class="stat-header">
              <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M20.59 13.41l-7.17 7.17a2 2 0 01-2.83 0L2 12V2h10l8.59 8.59a2 2 0 010 2.82z"/><line x1="7" y1="7" x2="7.01" y2="7"/></svg>
              <span>标签分布</span>
            </div>
            <div class="tag-cloud">
              <span v-for="t in dailyTags" :key="t.tag" class="cloud-tag" :class="tagClass(t.tag)">{{ t.tag }} <em>{{ t.count }}</em></span>
            </div>
          </div>

          <div class="stat-card">
            <div class="stat-header">
              <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="10"/><polyline points="12 6 12 12 16 14"/></svg>
              <span>专题列表</span>
            </div>
            <div v-for="(section, idx) in dailyData.sections" :key="section.tag" class="section-nav-item" @click="scrollToSection(idx)">
              <span class="section-nav-idx">{{ String(idx + 1).padStart(2, '0') }}</span>
              <span class="section-nav-name">{{ section.tag }}</span>
              <span class="section-nav-count">{{ section.count }}</span>
            </div>
          </div>
        </aside>
      </div>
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
        <h2 class="detail-title">{{ detailItem.title }}</h2>
        <div class="detail-meta">
          <span class="detail-time">{{ detailItem.publish_time || '' }}</span>
          <div v-if="detailItem.tags?.length" class="detail-tags">
            <span v-for="tag in detailItem.tags" :key="tag" class="article-tag" :class="tagClass(tag)">{{ tag }}</span>
          </div>
        </div>
        <div class="detail-body"><p>{{ detailItem.summary }}</p></div>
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
import { ref, computed, onMounted, watch } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import api from '@/api'
import dayjs from 'dayjs'
import 'dayjs/locale/zh-cn'
dayjs.locale('zh-cn')

const route = useRoute()
const router = useRouter()

const loading = ref(true)
const dailyData = ref(null)
const archive = ref([])
const latestDate = ref('')
const selectedDate = ref('')
const showAllArchive = ref(false)

const SECTION_EN = {
  '漏洞': 'VULNERABILITY', '数据泄露': 'DATA BREACH', 'APT': 'APT',
  '勒索软件': 'RANSOMWARE', 'Web安全': 'WEB SECURITY', '网络攻击': 'CYBER ATTACK',
  '密码学': 'CRYPTOGRAPHY', '移动安全': 'MOBILE SECURITY', '其他': 'OTHERS',
}

async function loadArchive() {
  try {
    const res = await api.get('/api/daily/archive/list')
    archive.value = res.data.data || []
    if (archive.value.length && archive.value[0].days.length) {
      latestDate.value = archive.value[0].days[0].date
    }
  } catch {}
}

async function loadDaily(date) {
  loading.value = true
  try {
    const url = date ? `/api/daily/${date}` : '/api/daily'
    const res = await api.get(url)
    dailyData.value = res.data.data
    if (dailyData.value?.date) selectedDate.value = dailyData.value.date
  } catch { dailyData.value = null }
  finally { loading.value = false }
}

function goLatest() { selectedDate.value = ''; showAllArchive.value = false; router.push('/daily') }
function goDate(date) { selectedDate.value = date; showAllArchive.value = false; router.push(`/daily/${date}`) }
function openDetail(item) { detailItem.value = item; detailVisible.value = true; recordHistory(item.id) }
async function recordHistory(newsId) {
  const token = localStorage.getItem('token')
  if (!token) return
  try { await api.post(`/api/user/history/${newsId}`, null, { headers: { Authorization: `Bearer ${token}` } }) } catch {}
}
function openOriginal() { if (detailItem.value?.url) window.open(detailItem.value.url, '_blank') }

const detailVisible = ref(false)
const detailItem = ref(null)

/* 右侧统计数据 */
const COLORS = ['#10b981', '#06b6d4', '#f59e0b', '#ec4899', '#a855f7', '#6366f1']
const dailySources = computed(() => {
  if (!dailyData.value?.sections) return []
  const map = {}
  dailyData.value.sections.forEach(s => s.items.forEach(item => {
    const src = item.source || '未知'
    map[src] = (map[src] || 0) + 1
  }))
  const max = Math.max(...Object.values(map), 1)
  return Object.entries(map).sort((a, b) => b[1] - a[1]).map(([name, count], i) => ({
    name, count, pct: (count / max) * 100, color: COLORS[i % COLORS.length]
  }))
})

const dailyTags = computed(() => {
  if (!dailyData.value?.sections) return []
  const map = {}
  dailyData.value.sections.forEach(s => s.items.forEach(item => {
    (item.tags || []).forEach(t => { if (!t.startsWith('sentiment:')) map[t] = (map[t] || 0) + 1 })
  }))
  return Object.entries(map).sort((a, b) => b[1] - a[1]).map(([tag, count]) => ({ tag, count }))
})

function scrollToSection(idx) {
  const els = document.querySelectorAll('.daily-section')
  if (els[idx]) els[idx].scrollIntoView({ behavior: 'smooth', block: 'start' })
}

function formatMonth(ym) { const [y, m] = ym.split('-'); return `${y} 年 ${parseInt(m)} 月` }

function formatChineseDate(date) {
  if (!date) return ''
  const d = dayjs(date)
  const cnNums = ['〇','一','二','三','四','五','六','七','八','九']
  const y = d.year().toString().split('').map(c => cnNums[+c]).join('')
  const m = cnNums[d.month() + 1]
  const day = d.date()
  const dayStr = day > 10 && day < 20 ? `十${cnNums[day - 10]}` : (day === 10 ? '十' : (day > 20 ? `二十${cnNums[day - 20]}` : cnNums[day]))
  const weekdays = ['星期日','星期一','星期二','星期三','星期四','星期五','星期六']
  return `${y}年${m}月${dayStr}日  ${weekdays[d.day()]}`
}

function formatArchiveDate(date) {
  if (!date) return ''
  const d = dayjs(date)
  const weekdays = ['周日','周一','周二','周三','周四','周五','周六']
  return `${d.month() + 1}月${d.date()}日 · ${weekdays[d.day()]}`
}

function sectionEnglish(tag) { return SECTION_EN[tag] || '' }

function tagClass(tag) {
  const map = { '漏洞': 'tag-vuln', '数据泄露': 'tag-breach', 'APT': 'tag-apt', '勒索软件': 'tag-ransom', 'Web安全': 'tag-web', '网络攻击': 'tag-attack', '密码学': 'tag-crypto', '移动安全': 'tag-mobile',
    '成功': 'tag-positive', '突破': 'tag-positive', '修复': 'tag-positive', '防御': 'tag-positive', '升级': 'tag-positive', '保护': 'tag-positive', '安全': 'tag-positive',
    '攻击': 'tag-negative', '泄露': 'tag-negative', '勒索': 'tag-negative', '入侵': 'tag-negative', '后门': 'tag-negative', '木马': 'tag-negative', '钓鱼': 'tag-negative'
  }
  return map[tag] || 'tag-default'
}

onMounted(() => { loadArchive(); loadDaily(route.params.date || null) })
watch(() => route.params.date, (newDate) => { loadDaily(newDate || null) })
</script>

<style scoped>
.daily-page { min-height: calc(100vh - 56px); background: transparent; }
.daily-layout { display: grid; grid-template-columns: 240px 1fr; min-height: calc(100vh - 56px); }

.daily-main {
  display: grid;
  grid-template-columns: 1fr 280px;
  gap: 24px;
  padding: 0 24px 40px;
}

/* ══ 左侧导航 ══ */
.daily-side {
  background: var(--bg-card-solid); border-right: 1px solid var(--border);
  position: sticky; top: 56px; height: calc(100vh - 56px); overflow-y: auto;
}
.daily-side-nav { display: flex; flex-direction: column; height: 100%; }

.daily-side-latest {
  display: flex; flex-direction: column; padding: 14px 18px; margin: 12px 10px 8px;
  border-radius: 10px; cursor: pointer; border: 1px solid var(--border); transition: all 0.2s;
}
.daily-side-latest:hover, .daily-side-latest.active { border-color: var(--accent); background: var(--accent-dim); }
.latest-label { font-size: 12px; color: var(--text-dim); margin-bottom: 2px; }
.latest-date { font-size: 16px; font-weight: 700; color: var(--accent); font-family: 'SF Mono', monospace; }

.daily-side-months { flex: 1; padding: 0 10px; overflow-y: auto; }
.month-group { margin-bottom: 2px; }
.month-head {
  display: flex; justify-content: space-between; align-items: center;
  padding: 8px 10px; cursor: pointer; border-radius: 8px; list-style: none; transition: background 0.2s;
}
.month-head::-webkit-details-marker { display: none; }
.month-head::before { content: ''; display: none; }
.month-head:hover { background: var(--accent-dim); }
.month-label { font-size: 13px; font-weight: 600; color: var(--text-primary); }
.month-count { font-size: 11px; color: var(--text-dim); background: var(--bg-glass); padding: 1px 8px; border-radius: 10px; }

.day-list { list-style: none; padding: 0; margin: 0; }
.day-link {
  display: grid; grid-template-columns: auto 1fr auto; gap: 6px; align-items: center;
  padding: 5px 10px 5px 16px; cursor: pointer; border-radius: 8px; transition: all 0.2s;
  text-decoration: none; color: var(--text-secondary); font-size: 12.5px;
}
.day-link:hover { background: var(--accent-dim); color: var(--text-primary); }
.day-link.active { background: var(--accent-dim); color: var(--accent); font-weight: 600; }
.day-num { font-family: 'SF Mono', monospace; white-space: nowrap; }
.day-brief { overflow: hidden; text-overflow: ellipsis; white-space: nowrap; font-size: 12px; color: var(--text-dim); }
.day-count { font-size: 10.5px; color: var(--text-dim); white-space: nowrap; }

.daily-side-footer { padding: 12px 18px; border-top: 1px solid var(--border); }
.archive-link {
  display: block; text-align: center; padding: 8px; border-radius: 8px;
  color: var(--accent); font-size: 13px; font-weight: 600; cursor: pointer; transition: all 0.2s;
}
.archive-link:hover { background: var(--accent-dim); }

/* ══ 右侧内容 ══ */
.daily-content { padding: 24px 0 0; min-width: 0; }
.daily-loading { padding: 20px 0; }
.daily-empty { text-align: center; padding: 80px 24px; color: var(--text-dim); }
.daily-empty p { font-size: 15px; color: var(--text-secondary); }

/* VOL 信息条 */
.vol-bar {
  display: flex; align-items: center; gap: 10px; margin-bottom: 24px; font-size: 12px;
  color: var(--text-dim); text-transform: uppercase; letter-spacing: 0.08em;
  font-family: 'SF Mono', monospace;
}
.vol-line { width: 40px; height: 2px; background: var(--accent); border-radius: 1px; }
.vol-sep { opacity: 0.4; }

/* 大标题 */
.daily-masthead { margin-bottom: 36px; }
.masthead-title {
  font-size: 48px; font-weight: 900; color: var(--text-primary); margin: 0 0 10px;
  line-height: 1.2; letter-spacing: -0.02em;
}
.masthead-brand { background: var(--gradient-accent); -webkit-background-clip: text; -webkit-text-fill-color: transparent; background-clip: text; }
.masthead-date { font-size: 14px; color: var(--text-dim); letter-spacing: 0.05em; }

/* 分类段落 */
.daily-section { margin-bottom: 36px; }
.section-header {
  display: flex; align-items: baseline; gap: 12px; margin-bottom: 16px; padding-bottom: 12px;
  border-bottom: 2px solid var(--border);
}
.section-idx {
  font-size: 36px; font-weight: 900; color: var(--accent); opacity: 0.3;
  font-family: 'SF Mono', monospace; line-height: 1;
}
.section-title { font-size: 18px; font-weight: 700; color: var(--text-primary); margin: 0; }
.section-en {
  font-size: 11px; color: var(--text-dim); text-transform: uppercase; letter-spacing: 0.1em;
  font-family: 'SF Mono', monospace;
}
.section-count {
  margin-left: auto; font-size: 12px; color: var(--accent); background: var(--accent-dim);
  padding: 2px 10px; border-radius: 10px; font-weight: 600; white-space: nowrap;
}

.section-articles { display: flex; flex-direction: column; gap: 12px; }

.daily-article {
  padding: 18px 20px; background: var(--bg-card); backdrop-filter: blur(12px);
  border: 1px solid var(--border); border-radius: 12px; cursor: pointer; transition: all 0.3s ease;
}
.daily-article:hover { border-color: var(--border-hover); box-shadow: 0 4px 20px rgba(0,0,0,0.2); transform: translateX(4px); }

.article-title { font-size: 15.5px; font-weight: 600; color: var(--text-primary); margin: 0 0 8px; line-height: 1.5; transition: color 0.3s; }
.daily-article:hover .article-title { color: var(--text-primary); }

.article-meta { display: flex; align-items: center; gap: 8px; margin-bottom: 10px; flex-wrap: wrap; }
.article-source {
  font-size: 11.5px; font-weight: 600; color: var(--accent); background: var(--accent-dim);
  padding: 2px 8px; border-radius: 10px;
}
.article-tag { font-size: 10.5px; padding: 1px 7px; border-radius: 10px; }

.article-summary {
  font-size: 13px; line-height: 1.75; color: var(--text-secondary); margin: 0;
  display: -webkit-box; -webkit-line-clamp: 3; -webkit-box-orient: vertical; overflow: hidden;
}

/* ══ 归档视图 ══ */
.archive-masthead { text-align: center; margin-bottom: 40px; }
.archive-title { font-size: 28px; font-weight: 900; color: var(--text-primary); margin: 0 0 6px; }
.archive-sub { font-size: 12px; color: var(--text-dim); letter-spacing: 0.15em; font-family: 'SF Mono', monospace; text-transform: uppercase; }

.archive-month { margin-bottom: 24px; }
.archive-month-title { font-size: 15px; font-weight: 700; color: var(--text-primary); margin: 0 0 10px; padding-left: 4px; }

.archive-row {
  display: grid; grid-template-columns: 120px 1fr auto; gap: 16px; align-items: center;
  padding: 14px 16px; border-bottom: 1px solid var(--border); cursor: pointer; transition: all 0.2s;
}
.archive-row:hover { background: var(--accent-dim); transform: translateX(4px); }
.archive-date { font-size: 13px; color: var(--accent); font-weight: 600; font-family: 'SF Mono', monospace; white-space: nowrap; }
.archive-headline { font-size: 14px; color: var(--text-primary); font-weight: 500; overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
.archive-count { font-size: 12px; color: var(--text-dim); white-space: nowrap; }

/* 标签颜色 */
.tag-vuln { background: rgba(239,68,68,0.12); color: #f87171; }
.tag-breach { background: rgba(245,158,11,0.12); color: #fbbf24; }
.tag-apt { background: rgba(168,85,247,0.12); color: #c084fc; }
.tag-ransom { background: rgba(236,72,153,0.12); color: #f472b6; }
.tag-web { background: rgba(6,182,212,0.12); color: #22d3ee; }
.tag-attack { background: rgba(239,68,68,0.12); color: #f87171; }
.tag-crypto { background: rgba(16,185,129,0.12); color: #34d399; }
.tag-mobile { background: rgba(99,102,241,0.12); color: #818cf8; }
.tag-default { background: rgba(255,255,255,0.06); color: #8892b0; }
.tag-positive { background: rgba(16,185,129,0.12); color: #34d399; }
.tag-negative { background: rgba(239,68,68,0.12); color: #f87171; }

/* 详情弹窗 */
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

/* ══ 右侧统计面板 ══ */
.daily-stats {
  position: sticky;
  top: 70px;
  display: flex;
  flex-direction: column;
  gap: 14px;
  padding-top: 24px;
}

.stat-card {
  background: var(--bg-card);
  backdrop-filter: blur(16px);
  border: 1px solid var(--border);
  border-radius: 12px;
  padding: 16px;
  transition: all 0.35s;
}
.stat-card:hover { border-color: rgba(16,185,129,0.2); }

.stat-header {
  display: flex;
  align-items: center;
  gap: 8px;
  font-size: 13px;
  font-weight: 600;
  color: var(--text-primary);
  margin-bottom: 12px;
  padding-bottom: 10px;
  border-bottom: 1px solid var(--border);
}
.stat-header svg { color: var(--accent); opacity: 0.8; }

.stat-row {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 6px 0;
  font-size: 13px;
}
.stat-label { color: var(--text-secondary); }
.stat-val { color: var(--accent); font-weight: 700; font-size: 18px; }

.stat-bar-row {
  display: grid;
  grid-template-columns: 80px 1fr 30px;
  gap: 8px;
  align-items: center;
  margin-bottom: 8px;
}
.stat-bar-name { font-size: 11.5px; color: var(--text-secondary); overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
.stat-bar-track { height: 6px; background: var(--bg-glass); border-radius: 3px; overflow: hidden; }
.stat-bar-fill { height: 100%; border-radius: 3px; transition: width 0.8s ease; }
.stat-bar-num { font-size: 11px; color: var(--text-dim); text-align: right; font-family: 'SF Mono', monospace; }

.tag-cloud { display: flex; flex-wrap: wrap; gap: 6px; }
.cloud-tag {
  display: inline-flex; align-items: center; gap: 3px; padding: 3px 10px;
  border-radius: 14px; font-size: 11px; transition: all 0.3s;
}
.cloud-tag em { font-style: normal; font-size: 10px; opacity: 0.6; }
.cloud-tag.tag-vuln { background: rgba(239,68,68,0.1); color: #f87171; }
.cloud-tag.tag-breach { background: rgba(245,158,11,0.1); color: #fbbf24; }
.cloud-tag.tag-apt { background: rgba(168,85,247,0.1); color: #c084fc; }
.cloud-tag.tag-ransom { background: rgba(236,72,153,0.1); color: #f472b6; }
.cloud-tag.tag-web { background: rgba(6,182,212,0.1); color: #22d3ee; }
.cloud-tag.tag-attack { background: rgba(239,68,68,0.1); color: #f87171; }
.cloud-tag.tag-crypto { background: rgba(16,185,129,0.1); color: #34d399; }
.cloud-tag.tag-mobile { background: rgba(99,102,241,0.1); color: #818cf8; }
.cloud-tag.tag-default { background: rgba(255,255,255,0.04); color: #8892b0; }

.section-nav-item {
  display: flex;
  align-items: center;
  gap: 8px;
  padding: 7px 8px;
  border-radius: 8px;
  cursor: pointer;
  transition: all 0.2s;
  font-size: 12.5px;
}
.section-nav-item:hover { background: var(--accent-dim); }
.section-nav-idx { color: var(--accent); font-weight: 700; font-family: 'SF Mono', monospace; opacity: 0.5; }
.section-nav-name { color: var(--text-secondary); flex: 1; overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
.section-nav-count { color: var(--text-dim); font-size: 11px; background: var(--bg-glass); padding: 1px 6px; border-radius: 8px; }

/* 响应式 */
@media (max-width: 1100px) {
  .daily-main { grid-template-columns: 1fr; }
  .daily-stats { position: static; display: grid; grid-template-columns: 1fr 1fr; gap: 12px; }
}
@media (max-width: 900px) {
  .daily-layout { grid-template-columns: 1fr; }
  .daily-side { position: static; height: auto; border-right: none; border-bottom: 1px solid var(--border); }
  .daily-main { padding: 0 12px 24px; }
  .masthead-title { font-size: 32px; }
  .daily-stats { grid-template-columns: 1fr; }
  .archive-row { grid-template-columns: 100px 1fr auto; gap: 10px; }
}
</style>
