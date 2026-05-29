<template>
  <div class="cyber-home" :class="{ 'sidebar-open': sidebarOpen }">
    <!-- ═══ 左侧导航栏 ═══ -->
    <aside class="app-sidebar" :class="{ open: sidebarOpen }">
      <div class="sidebar-brand">
        <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
          <path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z" />
        </svg>
        <span class="brand-text">CyberWatch</span>
      </div>

      <!-- 导航 -->
      <nav class="side-nav">
        <a class="side-link active" @click="sidebarOpen = false">
          <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M3 9l9-7 9 7v11a2 2 0 01-2 2H5a2 2 0 01-2-2z"/><polyline points="9 22 9 12 15 12 15 22"/></svg>
          <span>首页</span>
        </a>
        <a class="side-link" @click="goPage('/ai-news')">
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
        <!-- 今日快报 -->
        <div class="sidebar-section">
          <div class="sidebar-section-title">
            <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="10"/><polyline points="12 6 12 12 16 14"/></svg>
            今日快报
          </div>
          <div class="today-stats">
            <div class="today-total">
              <span class="today-num">{{ todayCount }}</span>
              <span class="today-label">条新资讯</span>
            </div>
            <div class="today-sources">
              <div v-for="s in todaySources" :key="s.source" class="today-src">
                <span class="today-src-name">{{ s.source }}</span>
                <span class="today-src-count">{{ s.count }}</span>
              </div>
            </div>
          </div>
        </div>

        <!-- 快捷收藏 -->
        <div v-if="recentBookmarks.length" class="sidebar-section">
          <div class="sidebar-section-title">
            <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><polygon points="12 2 15.09 8.26 22 9.27 17 14.14 18.18 21.02 12 17.77 5.82 21.02 7 14.14 2 9.27 8.91 8.26 12 2"/></svg>
            最近收藏
            <span class="sidebar-tag" @click.stop="goPage('/user')">更多</span>
          </div>
          <ul class="bookmark-list">
            <li v-for="b in recentBookmarks" :key="b.id" class="bookmark-item" @click="openUrl(b.url)">
              <span class="bookmark-title">{{ b.title }}</span>
              <span class="bookmark-time">{{ formatShortTime(b.publish_time) }}</span>
            </li>
          </ul>
        </div>

        <!-- 热门标签 -->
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

        <!-- 快速采集（管理员） -->
        <div v-if="isAdminUser" class="sidebar-section">
          <div class="sidebar-section-title">
            <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><polyline points="22 12 18 12 15 21 9 3 6 12 2 12"/></svg>
            快捷操作
          </div>
          <button class="sidebar-action-btn" :loading="opsCrawlLoading" @click="runCrawl">
            <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="10"/><polyline points="12 6 12 12 16 14"/></svg>
            {{ opsCrawlLoading ? '采集中...' : '立即采集' }}
          </button>
          <p v-if="opsResult" class="sidebar-result">{{ opsResult }}</p>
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

    <!-- 移动端顶栏 -->
    <div class="mobile-bar">
      <button class="hamburger" @click="sidebarOpen = !sidebarOpen">
        <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><line x1="3" y1="6" x2="21" y2="6"/><line x1="3" y1="12" x2="21" y2="12"/><line x1="3" y1="18" x2="21" y2="18"/></svg>
      </button>
      <span class="mobile-brand">CyberWatch</span>
    </div>

    <!-- ═══ 主内容区 ═══ -->
    <div class="main-wrapper">
      <!-- 中间内容 -->
      <div class="content-area">
        <!-- 页面标题 + 筛选栏 -->
        <header class="content-header">
          <div class="header-title-row">
            <h1 class="page-title">全部安全资讯</h1>
            <span class="page-subtitle">网络安全情报实时聚合</span>
          </div>
          <div class="filter-bar">
            <!-- 来源筛选 -->
            <div class="segmented" role="group" aria-label="来源筛选">
              <button v-for="s in sourceSegs" :key="s.value" class="seg-item" :class="{ active: params.source === s.value }" @click="params.source = s.value; params.page = 1; fetchNews()">
                {{ s.label }}
              </button>
            </div>
            <!-- 分类筛选 -->
            <div class="segmented" role="group" aria-label="分类筛选">
              <button v-for="t in tagSegs" :key="t.value" class="seg-item" :class="{ active: params.tag === t.value }" @click="filterByTag(t.value)">
                {{ t.label }}
              </button>
            </div>
            <!-- 搜索 + 日期 -->
            <div class="filter-extra">
              <el-input v-model="params.keyword" :prefix-icon="Search" placeholder="搜索标题/摘要…" clearable size="default" class="filter-search" @input="onSearchInput" @clear="onSearchClear" />
              <el-date-picker v-model="dateRange" type="daterange" range-separator="至" start-placeholder="开始" end-placeholder="结束" value-format="YYYY-MM-DD" size="default" class="filter-date" @change="handleDateChange" />
            </div>
          </div>
        </header>

        <!-- 时间线 -->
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
                <div class="timeline-card" @click="goDetail(item)">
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
          <p>暂无资讯数据</p>
        </div>

        <div v-if="total > 0" class="pagination-bar">
          <el-pagination background layout="total, prev, pager, next, jumper" :total="total" :page-size="params.size" :current-page="params.page" @current-change="handlePageChange" />
        </div>
      </div>

      <!-- ═══ 右侧统计面板（保留） ═══ -->
      <aside class="stats-panel">
        <div class="stats-card overview-card">
          <div class="stats-card-header">
            <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M18 20V10"/><path d="M12 20V4"/><path d="M6 20v-6"/></svg>
            <span>数据总览</span>
          </div>
          <div class="overview-grid">
            <div class="overview-item"><span class="overview-value">{{ statsData.total || 0 }}</span><span class="overview-label">资讯总量</span></div>
            <div class="overview-item"><span class="overview-value">{{ statsData.sources?.length || 0 }}</span><span class="overview-label">数据来源</span></div>
          </div>
        </div>
        <div class="stats-card chart-card">
          <div class="stats-card-header">
            <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="10"/><path d="M12 2a10 10 0 0110 10"/><path d="M12 2v10l7 7"/></svg>
            <span>来源分布</span>
          </div>
          <div ref="pieChartRef" class="chart-container"></div>
        </div>
        <div class="stats-card chart-card">
          <div class="stats-card-header">
            <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="3" y="3" width="18" height="18" rx="2"/><path d="M3 9h18"/></svg>
            <span>来源统计</span>
          </div>
          <div ref="barChartRef" class="chart-container"></div>
        </div>
        <div v-if="isAdminUser" class="stats-card admin-ops-card">
          <div class="stats-card-header">
            <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="3"/><path d="M19.4 15a1.65 1.65 0 00.33 1.82l.06.06a2 2 0 010 2.83 2 2 0 01-2.83 0l-.06-.06a1.65 1.65 0 00-1.82-.33 1.65 1.65 0 00-1 1.51V21a2 2 0 01-2 2 2 2 0 01-2-2v-.09A1.65 1.65 0 009 19.4a1.65 1.65 0 00-1.82.33l-.06.06a2 2 0 01-2.83 0 2 2 0 010-2.83l.06-.06A1.65 1.65 0 004.68 15a1.65 1.65 0 00-1.51-1H3a2 2 0 01-2-2 2 2 0 012-2h.09A1.65 1.65 0 004.6 9a1.65 1.65 0 00-.33-1.82l-.06-.06a2 2 0 010-2.83 2 2 0 012.83 0l.06.06A1.65 1.65 0 009 4.68a1.65 1.65 0 001-1.51V3a2 2 0 012-2 2 2 0 012 2v.09a1.65 1.65 0 001 1.51 1.65 1.65 0 001.82-.33l.06-.06a2 2 0 012.83 0 2 2 0 010 2.83l-.06.06A1.65 1.65 0 0019.4 9a1.65 1.65 0 001.51 1H21a2 2 0 012 2 2 2 0 01-2 2h-.09a1.65 1.65 0 00-1.51 1z"/></svg>
            <span>管理员工具</span>
          </div>
          <div class="ops-buttons">
            <el-button size="small" :loading="opsTagLoading" @click="runTagAll">{{ opsTagLoading ? '处理中...' : '自动打标签' }}</el-button>
            <el-button size="small" type="danger" :loading="opsCveLoading" @click="runCveScan">{{ opsCveLoading ? '扫描中...' : 'CVE 扫描' }}</el-button>
            <el-button size="small" type="info" :loading="opsCrawlLoading" @click="runCrawl">{{ opsCrawlLoading ? '采集中...' : '手动采集' }}</el-button>
          </div>
          <p v-if="opsResult" class="ops-result">{{ opsResult }}</p>
        </div>
        <div class="stats-card">
          <div class="stats-card-header">
            <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M20.59 13.41l-7.17 7.17a2 2 0 01-2.83 0L2 12V2h10l8.59 8.59a2 2 0 010 2.82z"/><line x1="7" y1="7" x2="7.01" y2="7"/></svg>
            <span>标签筛选</span>
            <el-button v-if="params.tag" text size="small" type="warning" @click="clearTag" style="margin-left:auto;">清除</el-button>
          </div>
          <div class="tag-cloud">
            <span v-for="t in tagsList" :key="t.tag" class="cloud-tag" :class="[tagClass(t.tag), { active: params.tag === t.tag }]" @click="filterByTag(t.tag)">{{ t.tag }}<em>{{ t.count }}</em></span>
          </div>
        </div>
        <div class="stats-card chart-card">
          <div class="stats-card-header">
            <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><polyline points="22 12 18 12 15 21 9 3 6 12 2 12"/></svg>
            <span>近期趋势</span>
          </div>
          <div ref="trendChartRef" class="chart-container"></div>
        </div>
      </aside>
    </div>

    <!-- 资讯详情弹窗 -->
    <el-dialog v-model="detailVisible" :title="null" width="640px" class="detail-dialog" :show-close="false" destroy-on-close>
      <template v-if="detailItem">
        <div class="detail-header">
          <span class="detail-source">{{ detailItem.source }}</span>
          <span v-if="detailItem.cves?.length" class="detail-cve">{{ detailItem.cves.length }} CVE</span>
          <button class="detail-close" @click="detailVisible = false">
            <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><line x1="18" y1="6" x2="6" y2="18"/><line x1="6" y1="6" x2="18" y2="18"/></svg>
          </button>
        </div>
        <h2 class="detail-title" v-html="detailItem.title"></h2>
        <div class="detail-meta">
          <span class="detail-time">{{ detailItem.publish_time || '时间未知' }}</span>
          <div v-if="detailItem.tags?.length" class="detail-tags">
            <span v-for="tag in detailItem.tags" :key="tag" class="tag-chip" :class="tagClass(tag)">{{ tag }}</span>
          </div>
        </div>
        <div class="detail-body">
          <p v-if="detailItem.content" v-html="detailItem.content"></p>
          <p v-else v-html="detailItem.summary"></p>
        </div>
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
import { ref, reactive, computed, onMounted, onUnmounted, watch, nextTick } from 'vue'
import { useRouter } from 'vue-router'
import { Search } from '@element-plus/icons-vue'
import { ElMessage } from 'element-plus'
import * as echarts from 'echarts'
import api from '@/api'
import { useTheme } from '@/utils/theme'
import dayjs from 'dayjs'
import utc from 'dayjs/plugin/utc'
import tz from 'dayjs/plugin/timezone'
import relativeTime from 'dayjs/plugin/relativeTime'
import 'dayjs/locale/zh-cn'

dayjs.extend(utc)
dayjs.extend(tz)
dayjs.tz.setDefault('Asia/Shanghai')
dayjs.extend(relativeTime)
dayjs.locale('zh-cn')

const router = useRouter()
const { theme, toggleTheme } = useTheme()
const sidebarOpen = ref(false)

/* ══════ 筛选选项 ══════ */
const sourceSegs = [
  { label: '全部', value: '' },
  { label: 'SeeBug', value: 'SeeBug' },
  { label: '安全客', value: '安全客' },
  { label: '先知社区', value: '先知社区' },
  { label: '嘶吼', value: '嘶吼' },
]
const tagSegs = [
  { label: '全部', value: '' },
  { label: '漏洞', value: '漏洞' },
  { label: 'APT', value: 'APT' },
  { label: '数据泄露', value: '数据泄露' },
  { label: '勒索软件', value: '勒索软件' },
  { label: 'Web安全', value: 'Web安全' },
  { label: '网络攻击', value: '网络攻击' },
]

/* ══════ 数据 ══════ */
const loading = ref(true)
const newsList = ref([])
const total = ref(0)
const params = reactive({ page: 1, size: 20, keyword: '', source: '', tag: '' })
const dateRange = ref(null)
const statsData = ref({ total: 0, sources: [], tags: [], trend: [] })
const tagsList = ref([])
const collapsedDays = ref({})

const pieChartRef = ref(null)
const barChartRef = ref(null)
const trendChartRef = ref(null)
let pieChart = null, barChart = null, trendChart = null
let resizeObserver = null, debounceTimer = null, refreshTimer = null

/* 管理员 */
const isAdminUser = computed(() => {
  const u = localStorage.getItem('user')
  if (!u) return false
  try { return JSON.parse(u).role === 'admin' } catch { return false }
})
const opsTagLoading = ref(false)
const opsCveLoading = ref(false)
const opsCrawlLoading = ref(false)
const opsResult = ref('')
function authH() { const t = localStorage.getItem('token'); return t ? { headers: { Authorization: `Bearer ${t}` } } : {} }

/* 侧边栏数据 */
const todayCount = ref(0)
const todaySources = ref([])
const recentBookmarks = ref([])

async function fetchTodayStats() {
  try {
    const res = await api.get('/api/stats')
    const d = res.data.data || {}
    const filtered = (d.sources || []).filter(s => s.source !== 'IT之家')
    todaySources.value = filtered.slice(0, 4)
    todayCount.value = filtered.reduce((sum, s) => sum + s.count, 0)
  } catch {}
}

async function fetchRecentBookmarks() {
  const token = localStorage.getItem('token')
  if (!token) return
  try {
    const res = await Promise.race([
      api.get('/api/user/bookmarks', { headers: { Authorization: `Bearer ${token}` } }),
      new Promise((_, reject) => setTimeout(() => reject(new Error('timeout')), 5000))
    ])
    recentBookmarks.value = (res.data.data || []).slice(0, 5)
  } catch {}
}

function openUrl(url) { if (url) window.open(url, '_blank') }
function formatShortTime(t) { return t ? dayjs(t).fromNow() : '' }

/* ══════ 时间线分组 ══════ */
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

function formatItemTime(t) {
  if (!t) return '--:--'
  const d = dayjs(t)
  return d.isValid() ? d.format('HH:mm') : '--:--'
}

function toggleDay(date) {
  collapsedDays.value[date] = !collapsedDays.value[date]
}

function dotClass(item) {
  if (item.cves?.length) return 'dot-danger'
  if (item.tags?.includes('漏洞')) return 'dot-danger'
  if (item.tags?.includes('APT')) return 'dot-purple'
  if (item.tags?.includes('数据泄露')) return 'dot-amber'
  return 'dot-default'
}

/* ══════ API ══════ */
async function fetchNews() {
  loading.value = true
  try {
    const query = { page: params.page, size: params.size, exclude_source: 'IT之家' }
    if (params.keyword) query.keyword = params.keyword
    if (params.source) query.source = params.source
    if (params.tag) query.tag = params.tag
    if (dateRange.value?.[0]) query.start_date = dateRange.value[0]
    if (dateRange.value?.[1]) query.end_date = dateRange.value[1]
    const res = await api.get('/api/news', { params: query })
    const d = res.data.data
    // 按发布时间从新到旧排序
    newsList.value = (d.list || []).sort((a, b) => (b.publish_time || '').localeCompare(a.publish_time || ''))
    total.value = d.total || 0
    // 收藏状态异步标记，不阻塞列表渲染
    markBookmarks()
  } catch (e) {
    console.error('[fetchNews]', e)
    ElMessage.error('获取资讯列表失败')
  } finally { loading.value = false }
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

async function fetchStats() {
  try {
    const res = await api.get('/api/stats')
    const raw = res.data.data || { total: 0, sources: [], tags: [], trend: [] }
    raw.sources = (raw.sources || []).filter(s => s.source !== 'IT之家')
    raw.total = raw.sources.reduce((sum, s) => sum + s.count, 0)
    statsData.value = raw
    tagsList.value = statsData.value.tags || []
    await nextTick(); initCharts()
  } catch {}
}

/* ══════ ECharts ══════ */
function initCharts() {
  const COLORS = ['#10b981', '#06b6d4', '#f59e0b', '#ec4899']
  if (pieChartRef.value) {
    pieChart = echarts.init(pieChartRef.value)
    const src = statsData.value.sources || []
    pieChart.setOption({
      tooltip: { trigger: 'item', backgroundColor: 'rgba(19,26,48,0.95)', borderColor: 'rgba(16,185,129,0.3)', textStyle: { color: '#c8d6e5' }, formatter: '{b}: {c} ({d}%)' },
      legend: { orient: 'horizontal', bottom: 0, itemWidth: 10, itemHeight: 10, itemGap: 14, textStyle: { color: '#8892b0', fontSize: 11 }, data: src.map(s => s.source) },
      series: [{ type: 'pie', radius: ['42%', '68%'], center: ['50%', '45%'], avoidLabelOverlap: true, itemStyle: { borderRadius: 6, borderWidth: 0 }, label: { show: false }, emphasis: { label: { show: true, fontSize: 13, fontWeight: 'bold', color: '#e2e8f0', formatter: '{b}\n{c} ({d}%)' }, itemStyle: { shadowBlur: 20, shadowColor: 'rgba(16,185,129,0.4)' } }, data: src.map((s, i) => ({ name: s.source, value: s.count, itemStyle: { color: COLORS[i % 4] } })), animationType: 'scale', animationEasing: 'elasticOut' }]
    })
  }
  if (barChartRef.value) {
    barChart = echarts.init(barChartRef.value)
    const src = statsData.value.sources || []
    barChart.setOption({
      tooltip: { trigger: 'axis', backgroundColor: 'rgba(19,26,48,0.95)', borderColor: 'rgba(16,185,129,0.3)', textStyle: { color: '#c8d6e5' } },
      grid: { top: 15, right: 15, bottom: 40, left: 45 },
      xAxis: { type: 'category', data: src.map(s => s.source), axisLine: { lineStyle: { color: 'rgba(255,255,255,0.08)' } }, axisLabel: { fontSize: 11, interval: 0, color: (val) => { const idx = src.findIndex(s => s.source === val); return COLORS[idx % 4] || '#8892b0' } } },
      yAxis: { type: 'value', splitLine: { lineStyle: { color: 'rgba(255,255,255,0.04)' } }, axisLabel: { color: '#8892b0' } },
      series: [{ type: 'bar', barWidth: 28, data: src.map((s, i) => {
        const c = COLORS[i % 4]
        return { value: s.count, itemStyle: { borderRadius: [6, 6, 0, 0], color: new echarts.graphic.LinearGradient(0, 0, 0, 1, [
          { offset: 0, color: c },
          { offset: 0.5, color: c + 'aa' },
          { offset: 1, color: c + '15' }
        ]) } }
      }), animationDuration: 1800, animationEasing: 'elasticOut' }]
    })
  }
  if (trendChartRef.value && statsData.value.trend?.length) {
    trendChart = echarts.init(trendChartRef.value)
    const trend = statsData.value.trend
    trendChart.setOption({
      tooltip: { trigger: 'axis', backgroundColor: 'rgba(19,26,48,0.95)', borderColor: 'rgba(16,185,129,0.3)', textStyle: { color: '#c8d6e5' } },
      grid: { top: 15, right: 15, bottom: 25, left: 40 },
      xAxis: { type: 'category', data: trend.map(t => t.date?.slice(5)), axisLine: { lineStyle: { color: 'rgba(255,255,255,0.08)' } }, axisLabel: { color: '#8892b0', fontSize: 10 } },
      yAxis: { type: 'value', splitLine: { lineStyle: { color: 'rgba(255,255,255,0.04)' } }, axisLabel: { color: '#8892b0' } },
      series: [{ type: 'line', smooth: true, symbol: 'circle', symbolSize: 6, lineStyle: { color: '#10b981', width: 2 }, areaStyle: { color: new echarts.graphic.LinearGradient(0, 0, 0, 1, [{ offset: 0, color: 'rgba(16,185,129,0.3)' }, { offset: 1, color: 'rgba(16,185,129,0.02)' }]) }, itemStyle: { color: '#10b981', borderColor: 'var(--bg-primary)', borderWidth: 2 }, data: trend.map(t => t.count), animationDuration: 1500, animationEasing: 'cubicOut' }]
    })
  }
}

function handleResize() { pieChart?.resize(); barChart?.resize(); trendChart?.resize() }

/* ══════ 事件 ══════ */
function onSearchInput() { clearTimeout(debounceTimer); debounceTimer = setTimeout(() => { params.page = 1; fetchNews() }, 400) }
function onSearchClear() { params.keyword = ''; params.page = 1; fetchNews() }
function handleDateChange() { params.page = 1; fetchNews() }
function handlePageChange(page) { params.page = page; fetchNews(); window.scrollTo({ top: 0, behavior: 'smooth' }) }
function goDetail(item) {
  detailItem.value = item
  detailVisible.value = true
  recordHistory(item.id)
}
async function recordHistory(newsId) {
  const token = localStorage.getItem('token')
  if (!token) return
  try { await api.post(`/api/user/history/${newsId}`, null, { headers: { Authorization: `Bearer ${token}` } }) } catch {}
}
const detailVisible = ref(false)
const detailItem = ref(null)
function openOriginal() { if (detailItem.value?.url) window.open(detailItem.value.url, '_blank') }
function goPage(path) { router.push(path); sidebarOpen.value = false }

function filterByTag(tag) { params.tag = params.tag === tag ? '' : tag; params.page = 1; fetchNews() }
function clearTag() { params.tag = ''; params.page = 1; fetchNews() }

function tagClass(tag) {
  const map = { '漏洞': 'tag-vuln', '数据泄露': 'tag-breach', 'APT': 'tag-apt', '勒索软件': 'tag-ransom', 'Web安全': 'tag-web', '网络攻击': 'tag-attack', '密码学': 'tag-crypto', '移动安全': 'tag-mobile',
    '成功': 'tag-positive', '突破': 'tag-positive', '修复': 'tag-positive', '防御': 'tag-positive', '升级': 'tag-positive', '保护': 'tag-positive', '安全': 'tag-positive',
    '攻击': 'tag-negative', '泄露': 'tag-negative', '勒索': 'tag-negative', '入侵': 'tag-negative', '漏洞': 'tag-vuln', '后门': 'tag-negative', '木马': 'tag-negative', '钓鱼': 'tag-negative'
  }
  return map[tag] || 'tag-default'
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

/* 管理员操作 */
async function runTagAll() { opsTagLoading.value = true; opsResult.value = ''; try { const r = await api.post('/api/admin/tag-all', null, authH()); opsResult.value = r.data.message; ElMessage.success('打标签完成') } catch (e) { opsResult.value = '失败'; ElMessage.error(e.response?.data?.detail || '失败') } finally { opsTagLoading.value = false } }
async function runCveScan() { opsCveLoading.value = true; opsResult.value = ''; try { const r = await api.post('/api/admin/scan-cve', null, authH()); opsResult.value = r.data.message; ElMessage.success('CVE 扫描完成') } catch (e) { opsResult.value = '失败'; ElMessage.error(e.response?.data?.detail || '失败') } finally { opsCveLoading.value = false } }
async function runCrawl() { opsCrawlLoading.value = true; opsResult.value = ''; try { const r = await api.post('/api/admin/crawl', null, authH()); opsResult.value = '采集已启动，稍后自动刷新'; ElMessage.success('采集已启动'); setTimeout(() => { fetchNews(); fetchStats(); fetchTodayStats() }, 8000) } catch (e) { opsResult.value = '失败'; ElMessage.error(e.response?.data?.detail || '失败') } finally { opsCrawlLoading.value = false } }

/* ══════ 生命周期 ══════ */
onMounted(async () => {
  fetchNews(); fetchStats(); fetchTodayStats(); fetchRecentBookmarks()
  // 每 3 分钟自动刷新资讯列表
  refreshTimer = setInterval(() => { fetchNews(); fetchTodayStats() }, 180000)
  resizeObserver = new ResizeObserver(handleResize)
  if (pieChartRef.value) resizeObserver.observe(pieChartRef.value)
  if (barChartRef.value) resizeObserver.observe(barChartRef.value)
  if (trendChartRef.value) resizeObserver.observe(trendChartRef.value)
})

onUnmounted(() => { clearTimeout(debounceTimer); clearInterval(refreshTimer); pieChart?.dispose(); barChart?.dispose(); trendChart?.dispose(); resizeObserver?.disconnect() })
</script>

<style scoped>
/* ════════════════════════════════════════════
   三栏布局
   ════════════════════════════════════════════ */
.cyber-home {
  --sidebar-w: 200px;
  --stats-w: 320px;
  min-height: 100vh;
  background: transparent;
  font-family: 'Inter', 'SF Pro Display', -apple-system, sans-serif;
}

.app-sidebar {
  position: fixed;
  top: 56px;
  left: 0;
  width: var(--sidebar-w);
  height: calc(100vh - 56px);
  background: var(--bg-card-solid);
  border-right: 1px solid var(--border);
  display: flex;
  flex-direction: column;
  z-index: 150;
  overflow-y: auto;
  transition: transform 0.3s ease;
}

.sidebar-brand {
  display: flex;
  align-items: center;
  gap: 10px;
  padding: 20px 18px 16px;
  color: var(--accent);
  border-bottom: 1px solid var(--border);
}
.sidebar-brand svg { flex-shrink: 0; }
.brand-text { font-size: 16px; font-weight: 700; background: var(--gradient-accent); -webkit-background-clip: text; -webkit-text-fill-color: transparent; background-clip: text; }

.side-nav { flex: 1; padding: 10px 8px; display: flex; flex-direction: column; gap: 2px; }
.side-link {
  display: flex;
  align-items: center;
  gap: 10px;
  padding: 10px 12px;
  border-radius: 10px;
  color: var(--text-secondary);
  font-size: 13.5px;
  cursor: pointer;
  transition: all 0.2s;
  text-decoration: none;
  border: none;
  background: none;
  width: 100%;
  text-align: left;
}
.side-link:hover { color: var(--text-primary); background: var(--accent-dim); }
.side-link.active { color: var(--accent); background: var(--accent-dim); }

.sidebar-scroll {
  flex: 1;
  overflow-y: auto;
  padding: 8px 0;
  border-top: 1px solid var(--border);
}

.sidebar-section {
  padding: 10px 12px 6px;
}

.sidebar-section-title {
  display: flex;
  align-items: center;
  gap: 6px;
  font-size: 11.5px;
  font-weight: 600;
  color: var(--text-dim);
  text-transform: uppercase;
  letter-spacing: 0.05em;
  margin-bottom: 8px;
}
.sidebar-section-title svg { color: var(--accent); opacity: 0.7; }
.sidebar-tag {
  margin-left: auto;
  font-size: 10.5px;
  color: var(--accent);
  cursor: pointer;
  text-transform: none;
  letter-spacing: 0;
  font-weight: 500;
}
.sidebar-tag:hover { text-decoration: underline; }

/* 今日快报 */
.today-stats { padding: 0 4px; }
.today-total {
  display: flex;
  align-items: baseline;
  gap: 6px;
  margin-bottom: 8px;
}
.today-num {
  font-size: 26px;
  font-weight: 800;
  background: var(--gradient-accent);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
}
.today-label { font-size: 12px; color: var(--text-dim); }

.today-sources { display: flex; flex-direction: column; gap: 4px; }
.today-src {
  display: flex;
  justify-content: space-between;
  align-items: center;
  font-size: 12px;
}
.today-src-name { color: var(--text-secondary); }
.today-src-count { color: var(--accent); font-weight: 600; font-family: 'SF Mono', monospace; font-size: 11.5px; }

/* 快捷收藏 */
.bookmark-list {
  list-style: none;
  padding: 0;
  margin: 0;
}
.bookmark-item {
  display: flex;
  flex-direction: column;
  gap: 2px;
  padding: 6px 8px;
  border-radius: 6px;
  cursor: pointer;
  transition: all 0.2s;
}
.bookmark-item:hover { background: var(--accent-dim); }
.bookmark-title {
  font-size: 12px;
  color: var(--text-secondary);
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
  line-height: 1.4;
}
.bookmark-item:hover .bookmark-title { color: var(--text-primary); }
.bookmark-time { font-size: 10px; color: var(--text-dim); }

/* 热门标签 */
.sidebar-tags {
  display: flex;
  flex-wrap: wrap;
  gap: 5px;
}
.sidebar-tag-chip {
  display: inline-flex;
  align-items: center;
  gap: 3px;
  padding: 3px 8px;
  border-radius: 12px;
  font-size: 11px;
  cursor: pointer;
  transition: all 0.2s;
  border: 1px solid transparent;
}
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
.sidebar-tag-chip.tag-mobile { background: rgba(99,102,241,0.1); color: #818cf8; }
.sidebar-tag-chip.tag-default { background: rgba(255,255,255,0.04); color: #8892b0; }

/* 快捷操作 */
.sidebar-action-btn {
  display: flex;
  align-items: center;
  gap: 6px;
  width: 100%;
  padding: 8px 12px;
  border: none;
  border-radius: 8px;
  background: var(--gradient-accent);
  color: #fff;
  font-size: 12.5px;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.3s;
  box-shadow: 0 2px 10px var(--accent-glow);
}
.sidebar-action-btn:hover {
  transform: translateY(-1px);
  box-shadow: 0 4px 15px var(--accent-glow);
}
.sidebar-result {
  font-size: 11px;
  color: var(--accent);
  margin: 6px 0 0;
  padding: 0 4px;
}

.sidebar-footer { padding: 8px; border-top: 1px solid var(--border); }
.theme-btn svg { color: var(--amber); }

.main-wrapper {
  margin-left: var(--sidebar-w);
  display: grid;
  grid-template-columns: 1fr var(--stats-w);
  gap: 20px;
  padding: 0 24px 40px;
  padding-top: 0;
  min-height: calc(100vh - 56px);
}

.mobile-bar { display: none; }

/* ════════════════════════════════════════════
   内容区头部
   ════════════════════════════════════════════ */
.content-area { min-width: 0; padding-top: 20px; }

.content-header { margin-bottom: 24px; }
.header-title-row { display: flex; align-items: baseline; gap: 12px; margin-bottom: 16px; }
.page-title { font-size: 22px; font-weight: 700; color: var(--text-primary); margin: 0; }
.page-subtitle { font-size: 13px; color: var(--text-dim); }

.filter-bar {
  display: flex;
  flex-wrap: wrap;
  gap: 10px;
  align-items: center;
}

/* 分段控件 */
.segmented {
  display: inline-flex;
  background: var(--bg-glass);
  border: 1px solid var(--border);
  border-radius: 10px;
  padding: 3px;
  gap: 2px;
}
.seg-item {
  padding: 6px 14px;
  border: none;
  border-radius: 8px;
  background: transparent;
  color: var(--text-secondary);
  font-size: 12.5px;
  cursor: pointer;
  transition: all 0.2s;
  white-space: nowrap;
}
.seg-item:hover { color: var(--text-primary); }
.seg-item.active {
  background: var(--accent-dim);
  color: var(--accent);
  font-weight: 600;
}

.filter-extra {
  display: flex;
  gap: 10px;
  align-items: center;
  margin-left: auto;
}
.filter-search { width: 180px; }
.filter-search :deep(.el-input__wrapper) { background: var(--bg-glass); border: 1px solid var(--border); box-shadow: none; border-radius: 8px; }
.filter-search :deep(.el-input__inner) { color: var(--text-primary); }
.filter-date { width: 240px; }
.filter-date :deep(.el-date-editor) { background: var(--bg-glass); border: 1px solid var(--border); border-radius: 8px; }
.filter-date :deep(.el-range-input) { color: var(--text-primary); background: transparent; }
.filter-date :deep(.el-range-input::placeholder) { color: var(--text-dim); }
.filter-date :deep(.el-range-separator) { color: var(--text-dim); }
.filter-date :deep(.el-range__icon) { color: var(--text-dim); }
.filter-date :deep(.el-range__close-icon) { color: var(--text-dim); }

/* ════════════════════════════════════════════
   时间线
   ════════════════════════════════════════════ */
.timeline-skeleton { display: flex; flex-direction: column; gap: 16px; }
.sk-row { display: flex; gap: 14px; align-items: flex-start; }
.sk-time { width: 40px; padding-top: 4px; }
.sk-card { flex: 1; background: var(--bg-card); border: 1px solid var(--border); border-radius: 12px; padding: 16px; }

.timeline-day { margin-bottom: 8px; }
.timeline-day-head {
  display: flex;
  align-items: center;
  gap: 10px;
  padding: 10px 4px;
  cursor: pointer;
  user-select: none;
  transition: color 0.2s;
}
.timeline-day-head:hover { color: var(--accent); }
.timeline-date { font-size: 14px; font-weight: 600; color: var(--text-primary); }
.timeline-count { font-size: 12px; color: var(--text-dim); }
.timeline-day-head svg { color: var(--text-dim); transition: transform 0.3s; }
.timeline-day-head svg.collapsed { transform: rotate(-90deg); }

.timeline-day-items {
  display: flex;
  flex-direction: column;
  gap: 0;
}

.timeline-item {
  display: grid;
  grid-template-columns: 48px 20px 1fr;
  gap: 0;
  align-items: start;
}

.timeline-time {
  font-size: 12px;
  color: var(--text-dim);
  text-align: right;
  padding-top: 16px;
  font-family: 'SF Mono', 'Cascadia Code', monospace;
}

.timeline-rail {
  display: flex;
  flex-direction: column;
  align-items: center;
  position: relative;
  min-height: 100%;
}
.timeline-rail::before {
  content: '';
  position: absolute;
  top: 0;
  bottom: 0;
  width: 2px;
  background: var(--border);
}
.timeline-dot {
  position: relative;
  z-index: 1;
  width: 10px;
  height: 10px;
  border-radius: 50%;
  margin-top: 18px;
  border: 2px solid var(--bg-primary);
}
.dot-default { background: var(--accent); }
.dot-danger { background: #ef4444; }
.dot-purple { background: #a855f7; }
.dot-amber { background: #f59e0b; }

.timeline-card {
  margin: 8px 0 8px 12px;
  padding: 16px 18px;
  background: var(--bg-card);
  backdrop-filter: blur(12px);
  border: 1px solid var(--border);
  border-radius: 12px;
  cursor: pointer;
  transition: all 0.3s ease;
}
.timeline-card:hover {
  border-color: var(--border-hover);
  box-shadow: 0 4px 20px rgba(0, 0, 0, 0.2), 0 0 30px rgba(16, 185, 129, 0.05);
  transform: translateX(4px);
}

.card-head {
  display: flex;
  align-items: center;
  gap: 8px;
  margin-bottom: 8px;
}
.card-source {
  font-size: 11.5px;
  font-weight: 600;
  color: var(--accent);
  background: var(--accent-dim);
  padding: 2px 8px;
  border-radius: 10px;
}
.card-cve {
  font-size: 11px;
  color: #f87171;
  background: rgba(239, 68, 68, 0.1);
  padding: 2px 8px;
  border-radius: 10px;
  font-weight: 500;
}
.card-bookmark {
  margin-left: auto;
  background: none;
  border: none;
  cursor: pointer;
  padding: 4px;
  opacity: 0.4;
  transition: all 0.3s;
  display: flex;
}
.card-bookmark:hover { opacity: 1; transform: scale(1.2); }
.timeline-card:hover .card-bookmark { opacity: 0.7; }

.card-title {
  font-size: 15px;
  font-weight: 600;
  line-height: 1.55;
  color: var(--text-primary);
  margin: 0 0 8px;
  display: -webkit-box;
  -webkit-line-clamp: 2;
  -webkit-box-orient: vertical;
  overflow: hidden;
  transition: color 0.3s;
}
.timeline-card:hover .card-title { color: var(--text-primary); }

.card-title :deep(mark), .card-summary :deep(mark) {
  background: linear-gradient(135deg, rgba(16, 185, 129, 0.2), rgba(6, 182, 212, 0.15));
  color: #6ee7b7;
  padding: 1px 5px;
  border-radius: 4px;
  font-style: normal;
  animation: markBreathe 2.5s ease-in-out infinite;
}

.card-summary {
  font-size: 13px;
  line-height: 1.7;
  color: var(--text-secondary);
  margin: 0 0 10px;
  display: -webkit-box;
  -webkit-line-clamp: 2;
  -webkit-box-orient: vertical;
  overflow: hidden;
}

.card-tags { display: flex; flex-wrap: wrap; gap: 5px; }
.tag-chip { display: inline-block; padding: 2px 8px; border-radius: 12px; font-size: 11px; font-weight: 500; }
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

/* 动画 */
.card-stagger-enter-active { animation: cardEnter 0.5s cubic-bezier(0.25, 0.46, 0.45, 0.94) both; animation-delay: calc(var(--i, 0) * 0.06s); }
.card-stagger-leave-active { animation: cardLeave 0.3s cubic-bezier(0.25, 0.46, 0.45, 0.94) both; }
.card-stagger-move { transition: transform 0.45s cubic-bezier(0.25, 0.46, 0.45, 0.94); }

@keyframes cardEnter { from { opacity: 0; transform: translateY(20px) scale(0.97); } to { opacity: 1; transform: translateY(0) scale(1); } }
@keyframes cardLeave { to { opacity: 0; transform: translateY(-10px) scale(0.97); } }
@keyframes markBreathe { 0%, 100% { box-shadow: 0 0 6px rgba(16, 185, 129, 0.1); } 50% { box-shadow: 0 0 14px rgba(16, 185, 129, 0.25); } }

/* 空状态 */
.empty-state { text-align: center; padding: 80px 24px; color: var(--text-dim); }
.empty-state svg { opacity: 0.3; margin-bottom: 16px; }
.empty-state p { font-size: 15px; color: var(--text-secondary); }

/* 分页 */
.pagination-bar { display: flex; justify-content: center; padding: 24px 0 8px; }
.pagination-bar :deep(.el-pagination) { --el-pagination-bg-color: transparent; --el-pagination-hover-color: var(--accent); }
.pagination-bar :deep(.el-pager li) { background: rgba(255,255,255,0.04); color: var(--text-secondary); border: 1px solid var(--border); border-radius: 8px; transition: all 0.3s; }
.pagination-bar :deep(.el-pager li:hover) { color: var(--accent); border-color: var(--accent); }
.pagination-bar :deep(.el-pager li.is-active) { background: linear-gradient(135deg, var(--accent), var(--blue)); color: #fff; border-color: transparent; }
.pagination-bar :deep(.btn-prev), .pagination-bar :deep(.btn-next) { background: rgba(255,255,255,0.04); color: var(--text-secondary); border: 1px solid var(--border); border-radius: 8px; }
.pagination-bar :deep(.el-pagination__total), .pagination-bar :deep(.el-pagination__jump) { color: var(--text-dim); font-size: 12px; }
.pagination-bar :deep(.el-pagination__jump .el-input__wrapper) { background: rgba(255,255,255,0.04); border: 1px solid var(--border); box-shadow: none; }
.pagination-bar :deep(.el-pagination__jump .el-input__inner) { color: var(--text-primary); }

/* ════════════════════════════════════════════
   右侧统计面板（保留原有样式）
   ════════════════════════════════════════════ */
.stats-panel { display: flex; flex-direction: column; gap: 14px; position: sticky; top: 70px; padding-top: 20px; }
.stats-card { background: var(--bg-card); backdrop-filter: blur(16px); border: 1px solid var(--border); border-radius: 12px; padding: 16px; transition: all 0.35s; }
.stats-card:hover { border-color: rgba(16,185,129,0.2); }
.stats-card-header { display: flex; align-items: center; gap: 8px; font-size: 13px; font-weight: 600; color: var(--text-primary); margin-bottom: 12px; padding-bottom: 10px; border-bottom: 1px solid var(--border); }
.stats-card-header svg { color: var(--accent); opacity: 0.8; }
.overview-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 10px; }
.overview-item { text-align: center; padding: 12px 10px; border-radius: 10px; background: rgba(255,255,255,0.02); border: 1px solid var(--border); transition: all 0.3s; }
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
.cloud-tag.tag-mobile { background: rgba(99,102,241,0.1); color: #818cf8; }
.cloud-tag.tag-default { background: rgba(255,255,255,0.04); color: #8892b0; }

/* 管理员操作 */
.admin-ops-card { border-color: rgba(16,185,129,0.2); }
.ops-buttons { display: flex; flex-direction: column; gap: 6px; }
.ops-buttons .el-button { width: 100%; margin: 0; background: var(--gradient-accent) !important; border: none !important; border-radius: 8px !important; box-shadow: 0 2px 10px var(--accent-glow); }
.ops-buttons .el-button:hover { transform: translateY(-1px); box-shadow: 0 4px 15px var(--accent-glow) !important; }
.ops-buttons .el-button--danger { background: linear-gradient(135deg, #ef4444, #f97316) !important; }
.ops-buttons .el-button--info { background: linear-gradient(135deg, #06b6d4, #3b82f6) !important; }
.ops-result { margin-top: 8px; font-size: 12px; color: var(--accent); margin-bottom: 0; }

/* ════════════════════════════════════════════
   响应式
   ════════════════════════════════════════════ */
@media (max-width: 1100px) {
  .main-wrapper { grid-template-columns: 1fr; }
  .stats-panel { position: static; display: grid; grid-template-columns: 1fr 1fr; gap: 12px; }
  .stats-panel .stats-card:first-child { grid-column: 1 / -1; }
}

@media (max-width: 900px) {
  :root { --sidebar-w: 0px; }
  .app-sidebar { transform: translateX(-100%); }
  .app-sidebar.open { transform: translateX(0); width: 220px; }
  .main-wrapper { margin-left: 0; padding: 0 14px 30px; }
  .mobile-bar { display: flex; align-items: center; gap: 12px; padding: 10px 14px; background: var(--bg-card-solid); border-bottom: 1px solid var(--border); position: sticky; top: 56px; z-index: 140; }
  .hamburger { background: none; border: none; color: var(--text-primary); cursor: pointer; padding: 4px; }
  .mobile-brand { font-size: 15px; font-weight: 700; background: var(--gradient-accent); -webkit-background-clip: text; -webkit-text-fill-color: transparent; background-clip: text; }
  .content-area { padding-top: 12px; }
  .stats-panel { grid-template-columns: 1fr; }
}

@media (max-width: 640px) {
  .filter-bar { flex-direction: column; align-items: stretch; }
  .filter-extra { margin-left: 0; flex-direction: column; }
  .filter-search, .filter-date { width: 100%; }
  .segmented { overflow-x: auto; -webkit-overflow-scrolling: touch; }
  .header-title-row { flex-direction: column; gap: 4px; }
  .timeline-item { grid-template-columns: 38px 16px 1fr; }
  .timeline-time { font-size: 11px; }
}

/* ════════════════════════════════════════════
   资讯详情弹窗
   ════════════════════════════════════════════ */
.detail-dialog :deep(.el-dialog) {
  background: var(--bg-card-solid) !important;
  border: 1px solid var(--border);
  border-radius: 16px;
  box-shadow: 0 20px 60px rgba(0, 0, 0, 0.5);
}
.detail-dialog :deep(.el-dialog__body) { padding: 0; }
.detail-dialog :deep(.el-dialog__footer) { padding: 0 24px 20px; }

.detail-header {
  display: flex;
  align-items: center;
  gap: 8px;
  padding: 20px 24px 0;
}
.detail-source {
  font-size: 12px;
  font-weight: 600;
  color: var(--accent);
  background: var(--accent-dim);
  padding: 3px 10px;
  border-radius: 12px;
}
.detail-cve {
  font-size: 11px;
  color: #f87171;
  background: rgba(239, 68, 68, 0.1);
  padding: 2px 8px;
  border-radius: 10px;
}
.detail-close {
  margin-left: auto;
  background: none;
  border: none;
  color: var(--text-dim);
  cursor: pointer;
  padding: 4px;
  border-radius: 6px;
  transition: all 0.2s;
}
.detail-close:hover { color: var(--text-primary); background: var(--accent-dim); }

.detail-title {
  font-size: 20px;
  font-weight: 700;
  color: var(--text-primary);
  line-height: 1.5;
  margin: 12px 24px 0;
  padding: 0;
}
.detail-title :deep(mark) {
  background: linear-gradient(135deg, rgba(16, 185, 129, 0.2), rgba(6, 182, 212, 0.15));
  color: #6ee7b7;
  padding: 1px 5px;
  border-radius: 4px;
  font-style: normal;
}

.detail-meta {
  display: flex;
  align-items: center;
  gap: 10px;
  padding: 10px 24px 0;
  flex-wrap: wrap;
}
.detail-time {
  font-size: 12px;
  color: var(--text-dim);
  font-family: 'SF Mono', 'Cascadia Code', monospace;
}
.detail-tags { display: flex; gap: 5px; flex-wrap: wrap; }

.detail-body {
  padding: 16px 24px;
  max-height: 50vh;
  overflow-y: auto;
}
.detail-body p {
  font-size: 14px;
  line-height: 1.8;
  color: var(--text-secondary);
  margin: 0 0 12px;
  word-break: break-word;
}
.detail-body :deep(mark) {
  background: linear-gradient(135deg, rgba(16, 185, 129, 0.2), rgba(6, 182, 212, 0.15));
  color: #6ee7b7;
  padding: 1px 5px;
  border-radius: 4px;
}

.detail-btn {
  background: var(--gradient-accent) !important;
  border: none !important;
  border-radius: 10px !important;
  font-weight: 600 !important;
  box-shadow: 0 4px 15px var(--accent-glow);
  display: inline-flex;
  align-items: center;
  gap: 6px;
}
.detail-btn:hover {
  transform: translateY(-1px);
  box-shadow: 0 6px 20px var(--accent-glow) !important;
}
</style>
