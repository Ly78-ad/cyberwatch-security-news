<template>
  <div class="cyber-pro" @mousemove="handleMouseGlow">
    <!-- ═══ 全局背景层 ═══ -->
    <div class="bg-layer">
      <div class="bg-grid"></div>
      <div class="bg-radial"></div>
      <div class="bg-noise"></div>
      <div class="bg-scanline"></div>
    </div>

    <!-- ═══ 左侧导航 ═══ -->
    <aside class="pro-sidebar">
      <div class="sidebar-logo">
        <div class="logo-icon">
          <svg width="24" height="24" viewBox="0 0 24 24" fill="none">
            <path d="M12 2L3 7v6c0 5.55 3.84 10.74 9 12 5.16-1.26 9-6.45 9-12V7l-9-5z" stroke="url(#logoGrad)" stroke-width="1.5" fill="none"/>
            <path d="M12 8v4l3 3" stroke="url(#logoGrad)" stroke-width="1.5" stroke-linecap="round"/>
            <circle cx="12" cy="12" r="1" fill="#10b981"/>
            <defs>
              <linearGradient id="logoGrad" x1="3" y1="2" x2="21" y2="22">
                <stop offset="0%" stop-color="#10b981"/>
                <stop offset="100%" stop-color="#06b6d4"/>
              </linearGradient>
            </defs>
          </svg>
          <div class="logo-pulse"></div>
        </div>
        <div class="logo-text">
          <span class="logo-title">CyberWatch</span>
          <span class="logo-sub">PRO</span>
        </div>
      </div>

      <nav class="pro-nav">
        <div class="nav-label">作战中心</div>
        <a v-for="item in navItems" :key="item.id" class="nav-item" :class="{ active: activeNav === item.id }" @click="handleNavClick(item.id)">
          <span class="nav-icon" v-html="item.icon"></span>
          <span class="nav-text">{{ item.label }}</span>
          <span v-if="item.badge" class="nav-badge">{{ item.badge }}</span>
        </a>
      </nav>

      <div class="nav-divider"></div>

      <div class="risk-categories">
        <div class="nav-label">风险分类</div>
        <div v-for="cat in riskCategories" :key="cat.level" class="risk-cat-item" :class="'risk-' + cat.level">
          <span class="risk-dot"></span>
          <span class="risk-name">{{ cat.name }}</span>
          <span class="risk-count">{{ cat.count }}</span>
        </div>
      </div>

      <div class="nav-divider"></div>

      <div class="quick-filters">
        <div class="nav-label">快捷筛选</div>
        <div class="filter-chips">
          <span v-for="f in quickFilters" :key="f" class="filter-chip" :class="{ active: activeFilter === f }" @click="activeFilter = activeFilter === f ? '' : f">
            {{ f }}
          </span>
        </div>
      </div>

      <div class="sidebar-bottom">
        <button class="ai-entry-btn" @click="aiChatOpen = !aiChatOpen">
          <span class="ai-icon">
            <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5">
              <path d="M12 2a4 4 0 014 4v2a4 4 0 01-8 0V6a4 4 0 014-4z"/>
              <path d="M8 14s-4 2-4 6h16c0-4-4-6-4-6"/>
              <circle cx="9" cy="8" r="0.5" fill="currentColor"/>
              <circle cx="15" cy="8" r="0.5" fill="currentColor"/>
            </svg>
          </span>
          <span>CyberWatch AI</span>
          <span class="ai-status-dot"></span>
        </button>
        <button class="back-to-classic" @click="router.push('/')">
          <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5">
            <path d="M19 12H5M12 19l-7-7 7-7"/>
          </svg>
          返回经典版
        </button>
      </div>
    </aside>

    <!-- ═══ 主内容区 ═══ -->
    <main class="pro-main">
      <!-- SOC Header -->
      <header class="soc-header">
        <div class="soc-left">
          <div class="live-indicator">
            <span class="live-dot"></span>
            <span class="live-text">LIVE</span>
          </div>
          <div class="soc-status">
            <span class="status-label">威胁情报采集运行中</span>
            <span class="status-time">上次同步: {{ currentTime }}</span>
          </div>
        </div>
        <div class="soc-metrics">
          <div class="metric-item">
            <span class="metric-value critical">{{ mockStats.todayThreats }}</span>
            <span class="metric-label">今日威胁</span>
          </div>
          <div class="metric-divider"></div>
          <div class="metric-item">
            <span class="metric-value warning">{{ mockStats.highRisk }}</span>
            <span class="metric-label">高风险</span>
          </div>
          <div class="metric-divider"></div>
          <div class="metric-item">
            <span class="metric-value danger pulse-text">{{ mockStats.critical }}</span>
            <span class="metric-label">严重</span>
          </div>
          <div class="metric-divider"></div>
          <div class="metric-item">
            <span class="metric-value info">
              <span class="ai-engine-dot"></span>
              运行中
            </span>
            <span class="metric-label">AI 引擎</span>
          </div>
        </div>
        <div class="soc-right">
          <div class="threat-index">
            <span class="index-label">威胁指数</span>
            <div class="index-bar">
              <div class="index-fill" :style="{ width: mockStats.threatIndex + '%' }"></div>
            </div>
            <span class="index-value">{{ mockStats.threatIndex }}%</span>
          </div>
        </div>
      </header>

      <!-- 三栏主体 -->
      <div class="pro-body">
        <!-- 中间：资讯流 -->
        <section class="feed-section">
          <div class="feed-header">
            <h2 class="feed-title">{{ navTitleMap[activeNav] }}</h2>
            <div class="feed-controls">
              <div class="view-toggle">
                <button :class="{ active: viewMode === 'timeline' }" @click="viewMode = 'timeline'">
                  <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><line x1="8" y1="6" x2="21" y2="6"/><line x1="8" y1="12" x2="21" y2="12"/><line x1="8" y1="18" x2="21" y2="18"/><circle cx="4" cy="6" r="1"/><circle cx="4" cy="12" r="1"/><circle cx="4" cy="18" r="1"/></svg>
                </button>
                <button :class="{ active: viewMode === 'grid' }" @click="viewMode = 'grid'">
                  <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="3" y="3" width="7" height="7"/><rect x="14" y="3" width="7" height="7"/><rect x="3" y="14" width="7" height="7"/><rect x="14" y="14" width="7" height="7"/></svg>
                </button>
              </div>
              <div class="sort-select">
                <select v-model="sortBy">
                  <option value="latest">最新发布</option>
                  <option value="risk">风险评分</option>
                  <option value="critical">严重优先</option>
                </select>
              </div>
            </div>
          </div>

          <!-- 资讯卡片列表 -->
          <TransitionGroup name="feed-card" tag="div" :class="['feed-list', viewMode]">
            <div v-for="(item, idx) in filteredNews" :key="item.id" class="news-card" :class="'risk-' + item.riskLevel" :style="{ '--delay': idx * 0.06 + 's' }" @click="openDrawer(item)">
              <div class="card-glow"></div>
              <div class="card-border"></div>
              <div class="card-content">
                <!-- 卡片头部 -->
                <div class="card-top">
                  <div class="risk-badge" :class="'risk-' + item.riskLevel">
                    <span class="risk-icon">{{ riskIcon(item.riskLevel) }}</span>
                    <span>{{ item.riskLevel.toUpperCase() }}</span>
                  </div>
                  <div class="card-score">
                    <div class="score-ring" :style="{ '--score': item.riskScore }">
                      <svg viewBox="0 0 36 36">
                        <path class="score-bg" d="M18 2.0845 a 15.9155 15.9155 0 0 1 0 31.831 a 15.9155 15.9155 0 0 1 0 -31.831"/>
                        <path class="score-fill" :class="'score-' + item.riskLevel" :stroke-dasharray="item.riskScore * 10 + ', 100'" d="M18 2.0845 a 15.9155 15.9155 0 0 1 0 31.831 a 15.9155 15.9155 0 0 1 0 -31.831"/>
                      </svg>
                      <span class="score-num">{{ item.riskScore }}</span>
                    </div>
                  </div>
                </div>
                <!-- 标题 -->
                <h3 class="card-title">{{ item.title }}</h3>
                <!-- AI 摘要 -->
                <div class="ai-summary">
                  <span class="ai-tag">AI 分析</span>
                  <p>{{ item.aiSummary }}</p>
                </div>
                <!-- 攻击链 -->
                <div v-if="item.attackChain" class="attack-chain">
                  <span v-for="(step, si) in item.attackChain" :key="si" class="chain-step">
                    {{ step }}
                    <svg v-if="si < item.attackChain.length - 1" width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><polyline points="9 18 15 12 9 6"/></svg>
                  </span>
                </div>
                <!-- 底部信息 -->
                <div class="card-bottom">
                  <div class="card-meta">
                    <span class="meta-source">{{ item.source }}</span>
                    <span class="meta-time">{{ item.time }}</span>
                    <span v-if="item.cve" class="meta-cve">{{ item.cve }}</span>
                  </div>
                  <div class="card-tags">
                    <span v-for="tag in item.tags.slice(0, 3)" :key="tag" class="tag" :class="tagClass(tag)">{{ tag }}</span>
                  </div>
                </div>
                <!-- 影响范围 -->
                <div class="card-impact">
                  <span class="impact-label">影响范围:</span>
                  <span class="impact-value">{{ item.impact }}</span>
                </div>
              </div>
            </div>
          </TransitionGroup>
        </section>

        <!-- 右侧面板 -->
        <aside class="intel-panel">
          <!-- 威胁等级仪表盘 -->
          <div class="intel-card threat-gauge-card">
            <div class="intel-header">
              <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M10.29 3.86L1.82 18a2 2 0 001.71 3h16.94a2 2 0 001.71-3L13.71 3.86a2 2 0 00-3.42 0z"/><line x1="12" y1="9" x2="12" y2="13"/><line x1="12" y1="17" x2="12.01" y2="17"/></svg>
              <span>威胁等级</span>
            </div>
            <div class="gauge-container">
              <div class="gauge-arc">
                <svg viewBox="0 0 200 120">
                  <defs>
                    <linearGradient id="gaugeGrad" x1="0%" y1="0%" x2="100%" y2="0%">
                      <stop offset="0%" stop-color="#32D74B"/>
                      <stop offset="25%" stop-color="#FFD60A"/>
                      <stop offset="50%" stop-color="#FF9500"/>
                      <stop offset="75%" stop-color="#FF3B30"/>
                      <stop offset="100%" stop-color="#BF5AF2"/>
                    </linearGradient>
                  </defs>
                  <path d="M 20 100 A 80 80 0 0 1 180 100" fill="none" stroke="rgba(255,255,255,0.06)" stroke-width="12" stroke-linecap="round"/>
                  <path d="M 20 100 A 80 80 0 0 1 180 100" fill="none" stroke="url(#gaugeGrad)" stroke-width="12" stroke-linecap="round" :stroke-dasharray="gaugeArc" class="gauge-fill"/>
                  <line :x1="gaugeNeedleX" :y1="gaugeNeedleY" x2="100" y2="100" stroke="#fff" stroke-width="2" stroke-linecap="round" class="gauge-needle"/>
                  <circle cx="100" cy="100" r="6" fill="#1a1f36" stroke="rgba(255,255,255,0.3)" stroke-width="1.5"/>
                </svg>
              </div>
              <div class="gauge-labels">
                <span>低</span>
                <span>中</span>
                <span>高</span>
                <span>严重</span>
              </div>
              <div class="gauge-value">
                <span class="gauge-num" :class="'gauge-' + currentThreatLevel">{{ currentThreatScore }}</span>
                <span class="gauge-text">{{ currentThreatLevel.toUpperCase() }}</span>
              </div>
            </div>
          </div>

          <!-- CVE Top Ranking -->
          <div class="intel-card cve-card">
            <div class="intel-header">
              <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/></svg>
              <span>CVE 风险排行</span>
            </div>
            <div class="cve-list">
              <div v-for="(cve, i) in cveRanking" :key="cve.id" class="cve-item" :class="{ 'cve-critical': cve.score >= 9 }">
                <span class="cve-rank">#{{ i + 1 }}</span>
                <div class="cve-info">
                  <span class="cve-id">{{ cve.id }}</span>
                  <span class="cve-desc">{{ cve.desc }}</span>
                </div>
                <div class="cve-score-bar">
                  <div class="cve-score-fill" :style="{ width: cve.score * 10 + '%' }" :class="cveScoreClass(cve.score)"></div>
                  <span class="cve-score-num" :class="cveScoreClass(cve.score)">{{ cve.score }}</span>
                </div>
              </div>
            </div>
          </div>

          <!-- Global Attack Map -->
          <div class="intel-card map-card">
            <div class="intel-header">
              <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="10"/><line x1="2" y1="12" x2="22" y2="12"/><path d="M12 2a15.3 15.3 0 014 10 15.3 15.3 0 01-4 10 15.3 15.3 0 01-4-10 15.3 15.3 0 014-10z"/></svg>
              <span>全球攻击态势</span>
              <span class="live-tag">LIVE</span>
            </div>
            <div class="map-container">
              <svg viewBox="0 0 800 400" class="world-map">
                <!-- Simplified world map paths -->
                <g fill="none" stroke="rgba(16,185,129,0.15)" stroke-width="0.5">
                  <!-- North America -->
                  <path d="M 120 80 Q 160 60 200 80 Q 220 100 200 140 Q 180 160 160 150 Q 140 140 120 120 Z" />
                  <!-- South America -->
                  <path d="M 180 200 Q 200 180 220 200 Q 230 240 220 280 Q 200 300 180 280 Q 170 240 180 200 Z" />
                  <!-- Europe -->
                  <path d="M 360 80 Q 400 60 420 80 Q 430 100 420 120 Q 400 130 380 120 Q 360 110 360 80 Z" />
                  <!-- Africa -->
                  <path d="M 380 160 Q 420 140 440 160 Q 450 200 440 240 Q 420 260 400 240 Q 380 220 380 160 Z" />
                  <!-- Asia -->
                  <path d="M 460 60 Q 540 40 600 60 Q 640 80 620 120 Q 580 140 520 130 Q 480 120 460 100 Z" />
                  <!-- Australia -->
                  <path d="M 600 240 Q 640 220 660 240 Q 670 260 660 280 Q 640 290 620 280 Q 600 260 600 240 Z" />
                </g>
                <!-- Attack lines -->
                <g class="attack-lines">
                  <line v-for="(atk, i) in attackLines" :key="i" :x1="atk.x1" :y1="atk.y1" :x2="atk.x2" :y2="atk.y2" :stroke="atk.color" stroke-width="1" opacity="0.6" class="atk-line" :style="{ '--delay': i * 0.3 + 's' }"/>
                </g>
                <!-- Attack dots -->
                <g class="attack-dots">
                  <circle v-for="(dot, i) in attackDots" :key="i" :cx="dot.x" :cy="dot.y" r="4" :fill="dot.color" class="atk-dot" :style="{ '--delay': i * 0.2 + 's' }">
                    <animate attributeName="r" values="3;6;3" dur="2s" repeatCount="indefinite" :begin="i * 0.2 + 's'"/>
                    <animate attributeName="opacity" values="1;0.4;1" dur="2s" repeatCount="indefinite" :begin="i * 0.2 + 's'"/>
                  </circle>
                </g>
              </svg>
            </div>
          </div>

          <!-- Source Distribution -->
          <div class="intel-card source-card">
            <div class="intel-header">
              <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="10"/><path d="M12 2a10 10 0 0110 10"/><path d="M12 2v10l7 7"/></svg>
              <span>来源分布</span>
            </div>
            <div class="source-bars">
              <div v-for="src in sourceData" :key="src.name" class="source-bar-item">
                <div class="source-bar-header">
                  <span class="source-name">{{ src.name }}</span>
                  <span class="source-count">{{ src.count }}</span>
                </div>
                <div class="source-bar-track">
                  <div class="source-bar-fill" :style="{ width: (src.count / maxSourceCount * 100) + '%', background: src.color }"></div>
                </div>
              </div>
            </div>
          </div>

          <!-- Real-time Event Stream -->
          <div class="intel-card events-card">
            <div class="intel-header">
              <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><polyline points="22 12 18 12 15 21 9 3 6 12 2 12"/></svg>
              <span>实时事件流</span>
              <span class="event-counter">{{ eventStream.length }}</span>
            </div>
            <div class="event-stream">
              <TransitionGroup name="event-item" tag="div">
                <div v-for="evt in eventStream" :key="evt.id" class="event-row" :class="'evt-' + evt.type">
                  <span class="evt-time">{{ evt.time }}</span>
                  <span class="evt-dot"></span>
                  <span class="evt-msg">{{ evt.message }}</span>
                </div>
              </TransitionGroup>
            </div>
          </div>

          <!-- AI Detection Stats -->
          <div class="intel-card ai-stats-card">
            <div class="intel-header">
              <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 2a4 4 0 014 4v2a4 4 0 01-8 0V6a4 4 0 014-4z"/><path d="M8 14s-4 2-4 6h16c0-4-4-6-4-6"/></svg>
              <span>AI 检测准确率</span>
            </div>
            <div class="ai-accuracy">
              <div class="accuracy-ring">
                <svg viewBox="0 0 100 100">
                  <circle cx="50" cy="50" r="42" fill="none" stroke="rgba(255,255,255,0.04)" stroke-width="8"/>
                  <circle cx="50" cy="50" r="42" fill="none" stroke="url(#aiAccGrad)" stroke-width="8" stroke-linecap="round" stroke-dasharray="245 264" transform="rotate(-90 50 50)" class="accuracy-fill"/>
                  <defs>
                    <linearGradient id="aiAccGrad" x1="0%" y1="0%" x2="100%" y2="0%">
                      <stop offset="0%" stop-color="#10b981"/>
                      <stop offset="100%" stop-color="#06b6d4"/>
                    </linearGradient>
                  </defs>
                </svg>
                <span class="accuracy-num">93.7%</span>
              </div>
              <div class="accuracy-details">
                <div class="acc-row"><span class="acc-label">正确识别</span><span class="acc-val green">1,247</span></div>
                <div class="acc-row"><span class="acc-label">误报数量</span><span class="acc-val amber">84</span></div>
                <div class="acc-row"><span class="acc-label">已处理</span><span class="acc-val">1,420</span></div>
              </div>
            </div>
          </div>
        </aside>
      </div>
    </main>

    <!-- ═══ Detail Drawer ═══ -->
    <Transition name="drawer">
      <div v-if="drawerOpen" class="drawer-overlay" @click.self="drawerOpen = false">
        <div class="drawer-panel">
          <div class="drawer-header">
            <div class="drawer-risk" :class="'risk-' + drawerItem?.riskLevel">
              {{ drawerItem?.riskLevel?.toUpperCase() }}
            </div>
            <button class="drawer-close" @click="drawerOpen = false">
              <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><line x1="18" y1="6" x2="6" y2="18"/><line x1="6" y1="6" x2="18" y2="18"/></svg>
            </button>
          </div>
          <div class="drawer-body">
            <h2 class="drawer-title">{{ drawerItem?.title }}</h2>
            <div class="drawer-meta">
              <span>{{ drawerItem?.source }}</span>
              <span>{{ drawerItem?.time }}</span>
              <span v-if="drawerItem?.cve" class="drawer-cve">{{ drawerItem?.cve }}</span>
            </div>
            <div class="drawer-score-section">
              <div class="drawer-score">
                <span class="drawer-score-label">AI 风险评分</span>
                <span class="drawer-score-value" :class="'score-' + drawerItem?.riskLevel">{{ drawerItem?.riskScore }} / 10</span>
              </div>
              <div class="drawer-impact">
                <span class="drawer-impact-label">影响范围</span>
                <span class="drawer-impact-value">{{ drawerItem?.impact }}</span>
              </div>
            </div>
            <div class="drawer-section">
              <h4>AI 分析</h4>
              <p>{{ drawerItem?.aiSummary }}</p>
            </div>
            <div v-if="drawerItem?.attackChain" class="drawer-section">
              <h4>攻击链</h4>
              <div class="drawer-chain">
                <div v-for="(step, i) in drawerItem.attackChain" :key="i" class="chain-node">
                  <div class="chain-dot"></div>
                  <span>{{ step }}</span>
                  <div v-if="i < drawerItem.attackChain.length - 1" class="chain-line"></div>
                </div>
              </div>
            </div>
            <div class="drawer-section">
              <h4>标签</h4>
              <div class="drawer-tags">
                <span v-for="tag in drawerItem?.tags" :key="tag" class="tag" :class="tagClass(tag)">{{ tag }}</span>
              </div>
            </div>
            <div class="drawer-section">
              <h4>建议操作</h4>
              <ul class="drawer-actions">
                <li>立即应用最新安全补丁</li>
                <li>审查并限制网络访问策略</li>
                <li>监控受影响系统异常行为</li>
                <li>更新 IDS/IPS 签名库</li>
              </ul>
            </div>
          </div>
        </div>
      </div>
    </Transition>

    <!-- ═══ AI Chat Widget ═══ -->
    <Transition name="chat">
      <div v-if="aiChatOpen" class="ai-chat-widget">
        <div class="chat-header">
          <div class="chat-avatar">
            <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5">
              <path d="M12 2a4 4 0 014 4v2a4 4 0 01-8 0V6a4 4 0 014-4z"/>
              <path d="M8 14s-4 2-4 6h16c0-4-4-6-4-6"/>
            </svg>
          </div>
          <div class="chat-info">
            <span class="chat-name">CyberWatch AI</span>
            <span class="chat-status">在线</span>
          </div>
          <button class="chat-close" @click="aiChatOpen = false">
            <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><line x1="18" y1="6" x2="6" y2="18"/><line x1="6" y1="6" x2="18" y2="18"/></svg>
          </button>
        </div>
        <div class="chat-messages">
          <div v-for="msg in chatMessages" :key="msg.id" class="chat-msg" :class="msg.role">
            <div class="msg-bubble">{{ msg.text }}</div>
          </div>
        </div>
        <div class="chat-input-area">
          <input v-model="chatInput" class="chat-input" placeholder="询问威胁情报、CVE 漏洞、安全建议..." @keyup.enter="sendChat" />
          <button class="chat-send" @click="sendChat">
            <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><line x1="22" y1="2" x2="11" y2="13"/><polygon points="22 2 15 22 11 13 2 9 22 2"/></svg>
          </button>
        </div>
        <div class="chat-suggestions">
          <span v-for="s in chatSuggestions" :key="s" class="chat-sug" @click="chatInput = s; sendChat()">{{ s }}</span>
        </div>
      </div>
    </Transition>

    <!-- AI Chat Toggle (when closed) -->
    <button v-if="!aiChatOpen" class="ai-chat-toggle" @click="aiChatOpen = true">
      <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5">
        <path d="M12 2a4 4 0 014 4v2a4 4 0 01-8 0V6a4 4 0 014-4z"/>
        <path d="M8 14s-4 2-4 6h16c0-4-4-6-4-6"/>
      </svg>
      <span class="toggle-pulse"></span>
    </button>
  </div>
</template>

<script setup>
import { ref, computed, onMounted, onUnmounted } from 'vue'
import { useRouter } from 'vue-router'

const router = useRouter()

// ═══ Navigation ═══
const activeNav = ref('dashboard')
const navItems = [
  { id: 'dashboard', label: '仪表盘', icon: '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><rect x="3" y="3" width="7" height="7"/><rect x="14" y="3" width="7" height="7"/><rect x="3" y="14" width="7" height="7"/><rect x="14" y="14" width="7" height="7"/></svg>', badge: '' },
  { id: 'threats', label: '威胁情报', icon: '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M10.29 3.86L1.82 18a2 2 0 001.71 3h16.94a2 2 0 001.71-3L13.71 3.86a2 2 0 00-3.42 0z"/><line x1="12" y1="9" x2="12" y2="13"/><line x1="12" y1="17" x2="12.01" y2="17"/></svg>', badge: '5' },
  { id: 'vulns', label: '漏洞管理', icon: '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/></svg>', badge: '12' },
  { id: 'intel', label: '情报分析', icon: '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><circle cx="12" cy="12" r="10"/><line x1="2" y1="12" x2="22" y2="12"/><path d="M12 2a15.3 15.3 0 014 10 15.3 15.3 0 01-4 10 15.3 15.3 0 01-4-10 15.3 15.3 0 014-10z"/></svg>', badge: '' },
  { id: 'reports', label: '安全报告', icon: '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M14 2H6a2 2 0 00-2 2v16a2 2 0 002 2h12a2 2 0 002-2V8z"/><polyline points="14 2 14 8 20 8"/><line x1="16" y1="13" x2="8" y2="13"/><line x1="16" y1="17" x2="8" y2="17"/></svg>', badge: '' },
]

const riskCategories = [
  { level: 'critical', name: '严重', count: 5 },
  { level: 'high', name: '高危', count: 23 },
  { level: 'medium', name: '中危', count: 47 },
  { level: 'low', name: '低危', count: 89 },
  { level: 'info', name: '信息', count: 156 },
]

const quickFilters = ['CVE', 'APT', 'Ransomware', 'Zero-Day', 'Phishing', 'RCE']
const activeFilter = ref('')

function handleNavClick(id) {
  if (id === 'reports') {
    router.push('/daily')
    return
  }
  activeNav.value = id
}

// ═══ View State ═══
const viewMode = ref('timeline')
const sortBy = ref('latest')
const currentTime = ref('')
let timeInterval = null

function updateTime() {
  const now = new Date()
  currentTime.value = now.toLocaleTimeString('en-US', { hour12: false })
}

// ═══ Mock Stats ═══
const mockStats = ref({
  todayThreats: 172,
  highRisk: 23,
  critical: 5,
  threatIndex: 73,
})

// ═══ Mock News Data ═══
const mockNews = ref([
  {
    id: 1,
    title: 'Apache Struts 框架发现严重远程代码执行漏洞',
    source: 'SeeBug',
    time: '2 小时前',
    riskLevel: 'critical',
    riskScore: 9.4,
    cve: 'CVE-2026-1234',
    aiSummary: '该漏洞允许通过 Apache Struts REST 插件中不安全的反序列化操作实现远程代码执行。攻击者可通过向使用 Jakarta Multipart 解析器的端点发送精心构造的 JSON 载荷来利用此漏洞。已在野外发现主动利用行为。',
    attackChain: ['初始访问', '权限提升', '远程代码执行', '数据窃取'],
    tags: ['漏洞', 'RCE', 'Web安全'],
    impact: '运行 Apache Struts 2.5.x - 6.x 的企业服务器',
    bookmarked: false,
  },
  {
    id: 2,
    title: 'APT41 组织发起针对金融机构的新一轮攻击活动',
    source: '安全客',
    time: '3 小时前',
    riskLevel: 'critical',
    riskScore: 9.1,
    cve: 'CVE-2026-5678',
    aiSummary: '发现 APT41 组织部署了针对东南亚银行 SWIFT 消息系统的新型后门变种。该攻击活动使用包含恶意 Office 文档的鱼叉式钓鱼邮件，利用 Microsoft Office 零日漏洞进行攻击。',
    attackChain: ['钓鱼攻击', '漏洞利用', '持久化', '横向移动', '数据窃取'],
    tags: ['APT', '网络攻击', '数据泄露'],
    impact: '亚太地区金融机构',
    bookmarked: true,
  },
  {
    id: 3,
    title: '新型勒索软件变种 "LockBit 4.0" 出现，具备增强逃逸能力',
    source: '先知社区',
    time: '5 小时前',
    riskLevel: 'high',
    riskScore: 8.2,
    cve: null,
    aiSummary: 'LockBit 新变种集成了先进的反分析技术，包括虚拟机检测、沙箱逃逸和加密载荷投递。该勒索软件采用间歇性加密方式加快加密过程。',
    attackChain: ['初始访问', '防御逃逸', '文件加密', '勒索索要'],
    tags: ['勒索软件', '网络攻击'],
    impact: '各行业 Windows 终端',
    bookmarked: false,
  },
  {
    id: 4,
    title: '流行 NPM 包 "utils-helper" 遭供应链攻击',
    source: '安全脉搏',
    time: '6 小时前',
    riskLevel: 'high',
    riskScore: 8.7,
    cve: 'CVE-2026-9012',
    aiSummary: 'NPM 包 "utils-helper"（周下载量超 200 万）通过维护者账号被接管而遭受投毒。恶意更新包含挖矿程序和针对环境变量及 SSH 密钥的数据窃取模块。',
    attackChain: ['账号接管', '供应链投毒', '加密挖矿', '凭据窃取'],
    tags: ['供应链攻击', '数据泄露'],
    impact: '使用 utils-helper v3.2.1 的 Node.js 应用',
    bookmarked: false,
  },
  {
    id: 5,
    title: '微软修复 73 个漏洞，包含 2 个零日漏洞',
    source: 'SeeBug',
    time: '8 小时前',
    riskLevel: 'high',
    riskScore: 8.5,
    cve: 'CVE-2026-3456 / CVE-2026-3457',
    aiSummary: '2026 年 6 月补丁星期二修复了 Windows、Office、Azure 和 Exchange 中的 73 个漏洞。其中两个零日漏洞正在被积极利用：Windows 内核权限提升漏洞和 Microsoft Outlook 欺骗漏洞。',
    attackChain: ['邮件投递', '身份欺骗', '凭据收割', '权限提升'],
    tags: ['漏洞', '修复', '零日漏洞'],
    impact: '所有受支持的 Windows 版本',
    bookmarked: true,
  },
  {
    id: 6,
    title: '云配置错误导致医疗科技初创公司超 1 亿用户数据泄露',
    source: '嘶吼',
    time: '10 小时前',
    riskLevel: 'medium',
    riskScore: 7.3,
    cve: null,
    aiSummary: '一家医疗科技初创公司配置错误的 AWS S3 存储桶暴露了敏感患者数据，包括个人身份信息、医疗记录和保险信息。该存储桶已公开可访问约 3 个月。',
    attackChain: ['配置错误', '数据暴露', '数据收割'],
    tags: ['数据泄露', '云安全'],
    impact: '北美地区医疗患者',
    bookmarked: false,
  },
  {
    id: 7,
    title: '新型钓鱼工具包 "PhaaS-X" 提供一站式攻击基础设施',
    source: '安全客',
    time: '12 小时前',
    riskLevel: 'medium',
    riskScore: 6.8,
    cve: null,
    aiSummary: '暗网上出现新的钓鱼即服务平台，提供完整的攻击基础设施，包括邮件模板、凭据收割页面和基于 Telegram 的自动化 C2 通道。该工具包针对 50 多个主流服务。',
    attackChain: ['钓鱼搭建', '邮件投递', '凭据收割', '账号接管'],
    tags: ['网络攻击', '钓鱼攻击'],
    impact: '主流在线服务用户',
    bookmarked: false,
  },
  {
    id: 8,
    title: 'Google Chrome 126 修复 V8 JavaScript 引擎严重漏洞',
    source: 'SeeBug',
    time: '14 小时前',
    riskLevel: 'medium',
    riskScore: 7.1,
    cve: 'CVE-2026-7890',
    aiSummary: 'Chrome V8 JavaScript 引擎中的类型混淆漏洞可能允许远程攻击者通过精心构造的 HTML 页面利用堆损坏。Google 已发布紧急更新修复此问题。',
    attackChain: ['恶意网站', '堆损坏', '沙箱逃逸'],
    tags: ['漏洞', '浏览器安全'],
    impact: '126.0.6478.56 之前的 Chrome 版本',
    bookmarked: false,
  },
])

const navFilterMap = {
  dashboard: null,
  threats: ['APT', '网络攻击', '钓鱼攻击', '勒索软件'],
  vulns: ['漏洞', 'RCE', '零日漏洞', '浏览器安全'],
  intel: ['数据泄露', '供应链攻击', '云安全'],
  reports: null,
}
const navTitleMap = {
  dashboard: '安全情报资讯流',
  threats: '威胁情报',
  vulns: '漏洞管理',
  intel: '情报分析',
  reports: '安全报告',
}

const filteredNews = computed(() => {
  let list = [...mockNews.value]
  // 导航筛选
  const navTags = navFilterMap[activeNav.value]
  if (navTags) {
    list = list.filter(n => n.tags.some(t => navTags.includes(t)))
  }
  // 快捷筛选
  if (activeFilter.value) {
    list = list.filter(n => n.tags.some(t => t.toLowerCase().includes(activeFilter.value.toLowerCase())) || (n.cve && activeFilter.value === 'CVE'))
  }
  if (sortBy.value === 'risk') {
    list.sort((a, b) => b.riskScore - a.riskScore)
  } else if (sortBy.value === 'critical') {
    const order = { critical: 0, high: 1, medium: 2, low: 3, info: 4 }
    list.sort((a, b) => order[a.riskLevel] - order[b.riskLevel])
  }
  return list
})

// ═══ CVE Ranking ═══
const cveRanking = [
  { id: 'CVE-2026-1234', desc: 'Apache Struts 远程代码执行', score: 9.8 },
  { id: 'CVE-2026-5678', desc: 'Office 零日漏洞', score: 9.4 },
  { id: 'CVE-2026-9012', desc: 'NPM 供应链攻击', score: 9.1 },
  { id: 'CVE-2026-3456', desc: 'Windows 内核提权', score: 8.8 },
  { id: 'CVE-2026-7890', desc: 'Chrome V8 类型混淆', score: 8.1 },
]

// ═══ Source Distribution ═══
const sourceData = [
  { name: 'SeeBug', count: 342, color: '#10b981' },
  { name: '安全客', count: 287, color: '#06b6d4' },
  { name: '先知社区', count: 198, color: '#f59e0b' },
  { name: '安全脉搏', count: 156, color: '#ec4899' },
  { name: '嘶吼', count: 134, color: '#8b5cf6' },
]
const maxSourceCount = computed(() => Math.max(...sourceData.map(s => s.count)))

// ═══ Attack Map ═══
const attackLines = [
  { x1: 180, y1: 100, x2: 400, y2: 90, color: '#FF3B30' },
  { x1: 550, y1: 80, x2: 400, y2: 90, color: '#FF9500' },
  { x1: 400, y1: 90, x2: 200, y2: 220, color: '#FFD60A' },
  { x1: 550, y1: 80, x2: 630, y2: 250, color: '#FF3B30' },
  { x1: 180, y1: 100, x2: 550, y2: 80, color: '#0A84FF' },
]
const attackDots = [
  { x: 180, y: 100, color: '#FF3B30' },
  { x: 400, y: 90, color: '#FF9500' },
  { x: 550, y: 80, color: '#FF3B30' },
  { x: 200, y: 220, color: '#FFD60A' },
  { x: 630, y: 250, color: '#FF3B30' },
  { x: 350, y: 170, color: '#0A84FF' },
]

// ═══ Event Stream ═══
const eventStream = ref([
  { id: 1, time: '14:32:07', type: 'critical', message: '检测到来自 185.x.x.42 的 CVE-2026-1234 漏洞利用尝试' },
  { id: 2, time: '14:31:45', type: 'high', message: 'SSH 服务暴力破解尝试 (10.0.2.15)' },
  { id: 3, time: '14:31:22', type: 'medium', message: '检测到可疑 DNS 查询指向已知 C2 域名' },
  { id: 4, time: '14:30:58', type: 'info', message: '新威胁情报源已摄入 (342 个指标)' },
  { id: 5, time: '14:30:15', type: 'high', message: '检测到恶意样本: Trojan.GenericKD.46821' },
  { id: 6, time: '14:29:44', type: 'medium', message: '10.0.1.88 出站流量异常' },
  { id: 7, time: '14:29:01', type: 'critical', message: '已阻止 DC-01 上的权限提升尝试' },
  { id: 8, time: '14:28:33', type: 'info', message: 'AI 模型已使用 1,247 个新样本完成重训练' },
])

// ═══ Threat Gauge ═══
const currentThreatScore = ref(73)
const currentThreatLevel = computed(() => {
  const s = currentThreatScore.value
  if (s >= 80) return 'critical'
  if (s >= 60) return 'high'
  if (s >= 40) return 'medium'
  return 'low'
})
const gaugeArc = computed(() => {
  const pct = currentThreatScore.value / 100
  const arcLength = 251.3 // approximate arc length
  return `${pct * arcLength} ${arcLength}`
})
const gaugeNeedleX = computed(() => {
  const angle = (currentThreatScore.value / 100) * Math.PI
  return 100 - 80 * Math.cos(angle)
})
const gaugeNeedleY = computed(() => {
  const angle = (currentThreatScore.value / 100) * Math.PI
  return 100 - 80 * Math.sin(angle)
})

// ═══ Drawer ═══
const drawerOpen = ref(false)
const drawerItem = ref(null)
function openDrawer(item) {
  drawerItem.value = item
  drawerOpen.value = true
}

// ═══ AI Chat ═══
const aiChatOpen = ref(false)
const chatInput = ref('')
const chatMessages = ref([
  { id: 1, role: 'assistant', text: '你好！我是 CyberWatch AI 安全助手。我可以帮你分析威胁情报、解读 CVE 漏洞、提供安全防护建议。请问有什么需要了解的？' },
])
const chatSuggestions = [
  '解读 CVE-2026-1234',
  '最新 APT 攻击活动',
  '如何防御 RCE 攻击',
]

function sendChat() {
  if (!chatInput.value.trim()) return
  const userMsg = { id: Date.now(), role: 'user', text: chatInput.value }
  chatMessages.value.push(userMsg)
  const question = chatInput.value
  chatInput.value = ''

  setTimeout(() => {
    let response = '正在分析当前威胁态势。基于最新情报，建议查看最新 CVE 公告并确保所有系统已打补丁。'
    if (question.toLowerCase().includes('cve')) {
      response = 'CVE-2026-1234 是 Apache Struts 中的严重远程代码执行漏洞（CVSS 9.8）。允许未经身份验证的攻击者通过精心构造的 JSON 载荷实现远程代码执行。建议立即打补丁。受影响版本：Struts 2.5.x 至 6.x。'
    } else if (question.toLowerCase().includes('apt')) {
      response = '当前 APT 活动：APT41 正在使用针对 SWIFT 系统的新型后门攻击亚太地区金融机构。Lazarus Group 被发现针对加密货币交易所发起攻击。建议监控相关威胁指标。'
    } else if (question.toLowerCase().includes('rce') || question.toLowerCase().includes('防御')) {
      response = '防御 RCE 攻击建议：1) 立即应用安全补丁，2) 部署 WAF 规则，3) 实施网络分段，4) 启用运行时应用自保护（RASP），5) 监控漏洞利用指标。'
    }
    chatMessages.value.push({ id: Date.now(), role: 'assistant', text: response })
  }, 800)
}

// ═══ Utilities ═══
function riskIcon(level) {
  const icons = { critical: '!!!', high: '!!', medium: '!', low: '~', info: 'i' }
  return icons[level] || '?'
}

function tagClass(tag) {
  const map = { '漏洞': 'tag-vuln', '数据泄露': 'tag-breach', 'APT': 'tag-apt', '勒索软件': 'tag-ransom', 'Web安全': 'tag-web', '网络攻击': 'tag-attack', '修复': 'tag-fix', '零日漏洞': 'tag-zero', '供应链攻击': 'tag-supply', '云安全': 'tag-cloud', '钓鱼攻击': 'tag-phish', '浏览器安全': 'tag-browser', 'RCE': 'tag-rce' }
  return map[tag] || 'tag-default'
}

function cveScoreClass(score) {
  if (score >= 9) return 'score-critical'
  if (score >= 7) return 'score-high'
  if (score >= 4) return 'score-medium'
  return 'score-low'
}

function handleMouseGlow(e) {
  const x = e.clientX
  const y = e.clientY
  document.documentElement.style.setProperty('--mouse-x', x + 'px')
  document.documentElement.style.setProperty('--mouse-y', y + 'px')
}

// ═══ Lifecycle ═══
onMounted(() => {
  updateTime()
  timeInterval = setInterval(updateTime, 1000)

  // Animate threat score
  setInterval(() => {
    const delta = (Math.random() - 0.5) * 6
    currentThreatScore.value = Math.max(20, Math.min(95, currentThreatScore.value + delta))
    currentThreatScore.value = Math.round(currentThreatScore.value)
  }, 3000)

  // Add events periodically
  let eventId = 100
  setInterval(() => {
    const types = ['critical', 'high', 'medium', 'info']
    const messages = [
      '终端 WKST-042 检测到可疑进程创建',
      'Linux 内核新漏洞披露',
      'B 网段检测到横向移动尝试',
      '威胁情报更新：摄入 15 个新 IOC 指标',
      '管理员账号检测到异常登录模式',
      '端口 443 识别到加密 C2 通信',
      '关键服务器 CS-01 文件完整性告警',
      'AI 模型检测到潜在零日漏洞利用模式',
    ]
    const now = new Date()
    const evt = {
      id: eventId++,
      time: now.toLocaleTimeString('en-US', { hour12: false }),
      type: types[Math.floor(Math.random() * types.length)],
      message: messages[Math.floor(Math.random() * messages.length)],
    }
    eventStream.value.unshift(evt)
    if (eventStream.value.length > 15) eventStream.value.pop()
  }, 4000)
})

onUnmounted(() => {
  clearInterval(timeInterval)
})
</script>

<style scoped>
/* ════════════════════════════════════════════
   CSS Variables - CyberWatch Pro
   ════════════════════════════════════════════ */
.cyber-pro {
  --pro-bg: #0B1020;
  --pro-bg-2: #0F172A;
  --pro-bg-3: #111827;
  --pro-card: rgba(15, 23, 42, 0.8);
  --pro-card-hover: rgba(20, 30, 55, 0.9);
  --pro-border: rgba(255, 255, 255, 0.06);
  --pro-border-hover: rgba(16, 185, 129, 0.3);
  --pro-text: #e2e8f0;
  --pro-text-2: #94a3b8;
  --pro-text-3: #475569;
  --pro-accent: #10b981;
  --pro-blue: #06b6d4;
  --pro-amber: #f59e0b;

  --risk-critical: #FF3B30;
  --risk-high: #FF9500;
  --risk-medium: #FFD60A;
  --risk-low: #32D74B;
  --risk-info: #0A84FF;

  --sidebar-w: 240px;
  --header-h: 56px;

  position: relative;
  min-height: 100vh;
  background: var(--pro-bg);
  color: var(--pro-text);
  font-family: 'Inter', 'SF Pro Display', -apple-system, BlinkMacSystemFont, sans-serif;
  overflow-x: hidden;
}

/* ═══ Background Layer ═══ */
.bg-layer {
  position: fixed;
  inset: 0;
  z-index: 0;
  pointer-events: none;
}
.bg-grid {
  position: absolute;
  inset: 0;
  background-image:
    linear-gradient(rgba(16, 185, 129, 0.03) 1px, transparent 1px),
    linear-gradient(90deg, rgba(16, 185, 129, 0.03) 1px, transparent 1px);
  background-size: 60px 60px;
}
.bg-radial {
  position: absolute;
  inset: 0;
  background:
    radial-gradient(ellipse 80% 50% at 20% 0%, rgba(16, 185, 129, 0.08), transparent),
    radial-gradient(ellipse 60% 40% at 80% 100%, rgba(6, 182, 212, 0.06), transparent),
    radial-gradient(ellipse 40% 30% at 50% 50%, rgba(99, 102, 241, 0.03), transparent);
}
.bg-noise {
  position: absolute;
  inset: 0;
  opacity: 0.015;
  background-image: url("data:image/svg+xml,%3Csvg viewBox='0 0 256 256' xmlns='http://www.w3.org/2000/svg'%3E%3Cfilter id='noise'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='0.9' numOctaves='4' stitchTiles='stitch'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23noise)'/%3E%3C/svg%3E");
}
.bg-scanline {
  position: absolute;
  inset: 0;
  background: repeating-linear-gradient(0deg, transparent, transparent 2px, rgba(0, 0, 0, 0.03) 2px, rgba(0, 0, 0, 0.03) 4px);
  animation: scanlineMove 8s linear infinite;
}
@keyframes scanlineMove {
  0% { transform: translateY(0); }
  100% { transform: translateY(4px); }
}

/* ═══ Left Sidebar ═══ */
.pro-sidebar {
  position: fixed;
  top: 0;
  left: 0;
  width: var(--sidebar-w);
  height: 100vh;
  background: rgba(11, 16, 32, 0.95);
  backdrop-filter: blur(20px);
  border-right: 1px solid var(--pro-border);
  display: flex;
  flex-direction: column;
  z-index: 100;
  overflow-y: auto;
}

.sidebar-logo {
  display: flex;
  align-items: center;
  gap: 12px;
  padding: 20px 20px 16px;
  border-bottom: 1px solid var(--pro-border);
}
.logo-icon {
  position: relative;
  width: 36px;
  height: 36px;
  display: flex;
  align-items: center;
  justify-content: center;
  background: rgba(16, 185, 129, 0.1);
  border-radius: 10px;
  border: 1px solid rgba(16, 185, 129, 0.2);
}
.logo-pulse {
  position: absolute;
  inset: -2px;
  border-radius: 12px;
  border: 1px solid rgba(16, 185, 129, 0.3);
  animation: logoPulse 2s ease-in-out infinite;
}
@keyframes logoPulse {
  0%, 100% { opacity: 0; transform: scale(1); }
  50% { opacity: 1; transform: scale(1.1); }
}
.logo-text { display: flex; align-items: baseline; gap: 6px; }
.logo-title {
  font-size: 16px;
  font-weight: 700;
  background: linear-gradient(135deg, #10b981, #06b6d4);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
}
.logo-sub {
  font-size: 10px;
  font-weight: 700;
  color: var(--pro-accent);
  background: rgba(16, 185, 129, 0.15);
  padding: 1px 6px;
  border-radius: 4px;
  letter-spacing: 0.1em;
}

/* Navigation */
.pro-nav {
  padding: 16px 12px 8px;
}
.nav-label {
  font-size: 10px;
  font-weight: 600;
  color: var(--pro-text-3);
  letter-spacing: 0.12em;
  text-transform: uppercase;
  padding: 0 8px 8px;
}
.nav-item {
  display: flex;
  align-items: center;
  gap: 10px;
  padding: 9px 12px;
  border-radius: 8px;
  color: var(--pro-text-2);
  cursor: pointer;
  transition: all 0.2s;
  text-decoration: none;
  font-size: 13px;
  position: relative;
}
.nav-item:hover {
  color: var(--pro-text);
  background: rgba(16, 185, 129, 0.06);
}
.nav-item.active {
  color: var(--pro-accent);
  background: rgba(16, 185, 129, 0.1);
}
.nav-item.active::before {
  content: '';
  position: absolute;
  left: 0;
  top: 50%;
  transform: translateY(-50%);
  width: 3px;
  height: 20px;
  background: var(--pro-accent);
  border-radius: 0 2px 2px 0;
}
.nav-icon { display: flex; opacity: 0.7; }
.nav-item.active .nav-icon { opacity: 1; }
.nav-badge {
  margin-left: auto;
  font-size: 10px;
  font-weight: 700;
  color: var(--risk-critical);
  background: rgba(255, 59, 48, 0.12);
  padding: 1px 6px;
  border-radius: 10px;
  min-width: 18px;
  text-align: center;
}

.nav-divider {
  height: 1px;
  background: var(--pro-border);
  margin: 8px 16px;
}

/* Risk Categories */
.risk-categories { padding: 8px 12px; }
.risk-cat-item {
  display: flex;
  align-items: center;
  gap: 8px;
  padding: 6px 12px;
  border-radius: 6px;
  font-size: 12px;
  color: var(--pro-text-2);
  cursor: pointer;
  transition: all 0.2s;
}
.risk-cat-item:hover { background: rgba(255, 255, 255, 0.03); }
.risk-dot {
  width: 8px;
  height: 8px;
  border-radius: 50%;
  flex-shrink: 0;
}
.risk-critical .risk-dot { background: var(--risk-critical); box-shadow: 0 0 8px rgba(255, 59, 48, 0.5); }
.risk-high .risk-dot { background: var(--risk-high); box-shadow: 0 0 8px rgba(255, 149, 0, 0.4); }
.risk-medium .risk-dot { background: var(--risk-medium); }
.risk-low .risk-dot { background: var(--risk-low); }
.risk-info .risk-dot { background: var(--risk-info); }
.risk-count {
  margin-left: auto;
  font-family: 'SF Mono', 'Cascadia Code', monospace;
  font-size: 11px;
  color: var(--pro-text-3);
}

/* Quick Filters */
.quick-filters { padding: 8px 12px; }
.filter-chips { display: flex; flex-wrap: wrap; gap: 6px; padding: 0 4px; }
.filter-chip {
  padding: 4px 10px;
  border-radius: 12px;
  font-size: 11px;
  color: var(--pro-text-3);
  background: rgba(255, 255, 255, 0.03);
  border: 1px solid var(--pro-border);
  cursor: pointer;
  transition: all 0.2s;
}
.filter-chip:hover {
  color: var(--pro-text-2);
  border-color: rgba(255, 255, 255, 0.1);
}
.filter-chip.active {
  color: var(--pro-accent);
  border-color: rgba(16, 185, 129, 0.4);
  background: rgba(16, 185, 129, 0.08);
}

/* Sidebar Bottom */
.sidebar-bottom {
  margin-top: auto;
  padding: 12px;
  border-top: 1px solid var(--pro-border);
}
.ai-entry-btn {
  display: flex;
  align-items: center;
  gap: 10px;
  width: 100%;
  padding: 10px 14px;
  border: 1px solid rgba(16, 185, 129, 0.2);
  border-radius: 10px;
  background: rgba(16, 185, 129, 0.06);
  color: var(--pro-accent);
  font-size: 13px;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.3s;
  position: relative;
}
.ai-entry-btn:hover {
  background: rgba(16, 185, 129, 0.12);
  border-color: rgba(16, 185, 129, 0.4);
  box-shadow: 0 0 20px rgba(16, 185, 129, 0.1);
}
.ai-status-dot {
  width: 6px;
  height: 6px;
  border-radius: 50%;
  background: var(--pro-accent);
  margin-left: auto;
  animation: statusPulse 2s ease-in-out infinite;
}
@keyframes statusPulse {
  0%, 100% { opacity: 1; box-shadow: 0 0 4px rgba(16, 185, 129, 0.6); }
  50% { opacity: 0.5; box-shadow: 0 0 8px rgba(16, 185, 129, 0.3); }
}
.back-to-classic {
  display: flex;
  align-items: center;
  gap: 6px;
  width: 100%;
  padding: 8px 14px;
  border: none;
  border-radius: 8px;
  background: transparent;
  color: var(--pro-text-3);
  font-size: 11px;
  cursor: pointer;
  transition: all 0.2s;
  margin-top: 6px;
}
.back-to-classic:hover { color: var(--pro-text-2); background: rgba(255, 255, 255, 0.03); }

/* ═══ Main Content ═══ */
.pro-main {
  margin-left: var(--sidebar-w);
  position: relative;
  z-index: 1;
  min-height: 100vh;
}

/* ═══ SOC Header ═══ */
.soc-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 0 24px;
  height: var(--header-h);
  background: rgba(11, 16, 32, 0.8);
  backdrop-filter: blur(16px);
  border-bottom: 1px solid var(--pro-border);
  position: sticky;
  top: 0;
  z-index: 50;
}
.soc-left { display: flex; align-items: center; gap: 16px; }
.live-indicator {
  display: flex;
  align-items: center;
  gap: 8px;
  background: rgba(255, 59, 48, 0.1);
  border: 1px solid rgba(255, 59, 48, 0.2);
  padding: 4px 12px;
  border-radius: 20px;
}
.live-dot {
  width: 8px;
  height: 8px;
  border-radius: 50%;
  background: var(--risk-critical);
  animation: livePulse 1.5s ease-in-out infinite;
}
@keyframes livePulse {
  0%, 100% { box-shadow: 0 0 0 0 rgba(255, 59, 48, 0.4); }
  50% { box-shadow: 0 0 0 6px rgba(255, 59, 48, 0); }
}
.live-text {
  font-size: 11px;
  font-weight: 700;
  color: var(--risk-critical);
  letter-spacing: 0.1em;
}
.status-label { font-size: 13px; color: var(--pro-text); font-weight: 500; }
.status-time { font-size: 11px; color: var(--pro-text-3); font-family: 'SF Mono', monospace; }

.soc-metrics {
  display: flex;
  align-items: center;
  gap: 20px;
}
.metric-item { text-align: center; }
.metric-value {
  display: flex;
  align-items: center;
  gap: 4px;
  font-size: 18px;
  font-weight: 700;
  font-family: 'SF Mono', monospace;
}
.metric-value.critical { color: var(--risk-critical); }
.metric-value.warning { color: var(--risk-high); }
.metric-value.danger { color: var(--risk-critical); }
.metric-value.info { color: var(--pro-accent); font-size: 12px; }
.metric-label { font-size: 10px; color: var(--pro-text-3); text-transform: uppercase; letter-spacing: 0.05em; }
.metric-divider { width: 1px; height: 30px; background: var(--pro-border); }
.ai-engine-dot {
  width: 6px;
  height: 6px;
  border-radius: 50%;
  background: var(--pro-accent);
  animation: statusPulse 2s ease-in-out infinite;
}
.pulse-text { animation: textPulse 3s ease-in-out infinite; }
@keyframes textPulse {
  0%, 100% { opacity: 1; }
  50% { opacity: 0.7; }
}

.soc-right { display: flex; align-items: center; }
.threat-index { display: flex; align-items: center; gap: 10px; }
.index-label { font-size: 11px; color: var(--pro-text-3); text-transform: uppercase; letter-spacing: 0.05em; }
.index-bar {
  width: 120px;
  height: 6px;
  background: rgba(255, 255, 255, 0.06);
  border-radius: 3px;
  overflow: hidden;
}
.index-fill {
  height: 100%;
  background: linear-gradient(90deg, var(--risk-low), var(--risk-medium), var(--risk-high), var(--risk-critical));
  border-radius: 3px;
  transition: width 1s ease;
}
.index-value {
  font-size: 14px;
  font-weight: 700;
  color: var(--risk-high);
  font-family: 'SF Mono', monospace;
}

/* ═══ Pro Body ═══ */
.pro-body {
  display: grid;
  grid-template-columns: 1fr 340px;
  gap: 20px;
  padding: 20px 24px 40px;
}

/* ═══ Feed Section ═══ */
.feed-section { min-width: 0; }
.feed-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin-bottom: 20px;
}
.feed-title {
  font-size: 18px;
  font-weight: 700;
  color: var(--pro-text);
  margin: 0;
}
.feed-controls { display: flex; align-items: center; gap: 12px; }
.view-toggle {
  display: flex;
  background: rgba(255, 255, 255, 0.03);
  border: 1px solid var(--pro-border);
  border-radius: 8px;
  padding: 2px;
}
.view-toggle button {
  padding: 6px 10px;
  border: none;
  border-radius: 6px;
  background: transparent;
  color: var(--pro-text-3);
  cursor: pointer;
  transition: all 0.2s;
  display: flex;
}
.view-toggle button.active {
  background: rgba(16, 185, 129, 0.1);
  color: var(--pro-accent);
}
.sort-select select {
  background: rgba(255, 255, 255, 0.03);
  border: 1px solid var(--pro-border);
  border-radius: 8px;
  padding: 6px 12px;
  color: var(--pro-text-2);
  font-size: 12px;
  cursor: pointer;
  outline: none;
}
.sort-select select:focus { border-color: var(--pro-accent); }

/* ═══ News Cards ═══ */
.feed-list.timeline { display: flex; flex-direction: column; gap: 16px; }
.feed-list.grid { display: grid; grid-template-columns: 1fr 1fr; gap: 16px; }

.news-card {
  position: relative;
  border-radius: 14px;
  cursor: pointer;
  transition: all 0.35s cubic-bezier(0.25, 0.46, 0.45, 0.94);
  animation: cardFadeIn 0.5s ease both;
  animation-delay: var(--delay);
}
@keyframes cardFadeIn {
  from { opacity: 0; transform: translateY(16px); }
  to { opacity: 1; transform: translateY(0); }
}

.card-glow {
  position: absolute;
  inset: -1px;
  border-radius: 15px;
  opacity: 0;
  transition: opacity 0.35s;
  z-index: 0;
}
.risk-critical .card-glow { background: radial-gradient(ellipse at center, rgba(255, 59, 48, 0.15), transparent 70%); }
.risk-high .card-glow { background: radial-gradient(ellipse at center, rgba(255, 149, 0, 0.12), transparent 70%); }
.risk-medium .card-glow { background: radial-gradient(ellipse at center, rgba(255, 214, 10, 0.1), transparent 70%); }
.news-card:hover .card-glow { opacity: 1; }

.card-border {
  position: absolute;
  inset: 0;
  border-radius: 14px;
  border: 1px solid var(--pro-border);
  transition: border-color 0.35s;
  z-index: 1;
  pointer-events: none;
}
.risk-critical .card-border { border-color: rgba(255, 59, 48, 0.15); }
.risk-high .card-border { border-color: rgba(255, 149, 0, 0.12); }
.news-card:hover .card-border {
  border-color: var(--pro-border-hover);
}
.risk-critical:hover .card-border { border-color: rgba(255, 59, 48, 0.4); }
.risk-high:hover .card-border { border-color: rgba(255, 149, 0, 0.4); }

.card-content {
  position: relative;
  z-index: 2;
  padding: 20px;
  background: var(--pro-card);
  backdrop-filter: blur(16px);
  border-radius: 14px;
  transition: background 0.35s;
}
.news-card:hover .card-content { background: var(--pro-card-hover); }
.news-card:hover { transform: translateY(-3px); }

.card-top {
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin-bottom: 12px;
}
.risk-badge {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  padding: 3px 10px;
  border-radius: 6px;
  font-size: 10px;
  font-weight: 700;
  letter-spacing: 0.08em;
}
.risk-badge.risk-critical { background: rgba(255, 59, 48, 0.15); color: var(--risk-critical); }
.risk-badge.risk-high { background: rgba(255, 149, 0, 0.15); color: var(--risk-high); }
.risk-badge.risk-medium { background: rgba(255, 214, 10, 0.12); color: var(--risk-medium); }
.risk-badge.risk-low { background: rgba(50, 215, 75, 0.12); color: var(--risk-low); }
.risk-badge.risk-info { background: rgba(10, 132, 255, 0.12); color: var(--risk-info); }
.risk-icon { font-family: 'SF Mono', monospace; font-size: 9px; }

.score-ring {
  position: relative;
  width: 42px;
  height: 42px;
}
.score-ring svg { width: 100%; height: 100%; transform: rotate(-90deg); }
.score-bg { fill: none; stroke: rgba(255, 255, 255, 0.04); stroke-width: 3; }
.score-fill { fill: none; stroke-width: 3; stroke-linecap: round; transition: stroke-dasharray 1s ease; }
.score-fill.score-critical { stroke: var(--risk-critical); }
.score-fill.score-high { stroke: var(--risk-high); }
.score-fill.score-medium { stroke: var(--risk-medium); }
.score-fill.score-low { stroke: var(--risk-low); }
.score-fill.score-info { stroke: var(--risk-info); }
.score-num {
  position: absolute;
  inset: 0;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 11px;
  font-weight: 700;
  font-family: 'SF Mono', monospace;
  color: var(--pro-text);
}

.card-title {
  font-size: 15px;
  font-weight: 600;
  line-height: 1.5;
  color: var(--pro-text);
  margin: 0 0 10px;
  transition: color 0.2s;
}
.news-card:hover .card-title { color: #fff; }

.ai-summary {
  margin-bottom: 10px;
  padding: 10px 12px;
  background: rgba(16, 185, 129, 0.04);
  border: 1px solid rgba(16, 185, 129, 0.08);
  border-radius: 8px;
}
.ai-tag {
  font-size: 9px;
  font-weight: 700;
  color: var(--pro-accent);
  letter-spacing: 0.1em;
  text-transform: uppercase;
  display: inline-block;
  margin-bottom: 4px;
}
.ai-summary p {
  font-size: 12.5px;
  line-height: 1.6;
  color: var(--pro-text-2);
  margin: 0;
  display: -webkit-box;
  -webkit-line-clamp: 2;
  -webkit-box-orient: vertical;
  overflow: hidden;
}

.attack-chain {
  display: flex;
  align-items: center;
  gap: 4px;
  margin-bottom: 12px;
  flex-wrap: wrap;
}
.chain-step {
  display: inline-flex;
  align-items: center;
  gap: 2px;
  font-size: 10px;
  color: var(--pro-text-3);
  background: rgba(255, 255, 255, 0.03);
  padding: 2px 8px;
  border-radius: 4px;
  border: 1px solid var(--pro-border);
}
.chain-step svg { color: var(--pro-text-3); opacity: 0.5; }

.card-bottom {
  display: flex;
  align-items: center;
  justify-content: space-between;
  flex-wrap: wrap;
  gap: 8px;
}
.card-meta {
  display: flex;
  align-items: center;
  gap: 10px;
}
.meta-source {
  font-size: 11px;
  font-weight: 600;
  color: var(--pro-accent);
  background: rgba(16, 185, 129, 0.1);
  padding: 2px 8px;
  border-radius: 4px;
}
.meta-time { font-size: 11px; color: var(--pro-text-3); }
.meta-cve {
  font-size: 10px;
  font-weight: 600;
  color: var(--risk-critical);
  background: rgba(255, 59, 48, 0.1);
  padding: 2px 6px;
  border-radius: 4px;
  font-family: 'SF Mono', monospace;
}
.card-tags { display: flex; gap: 4px; flex-wrap: wrap; }

.card-impact {
  margin-top: 10px;
  padding-top: 10px;
  border-top: 1px solid var(--pro-border);
  font-size: 11px;
}
.impact-label { color: var(--pro-text-3); margin-right: 6px; }
.impact-value { color: var(--pro-text-2); }

/* Tags */
.tag {
  display: inline-block;
  padding: 2px 8px;
  border-radius: 4px;
  font-size: 10px;
  font-weight: 500;
}
.tag-vuln { background: rgba(255, 59, 48, 0.1); color: #ff6b6b; }
.tag-breach { background: rgba(255, 149, 0, 0.1); color: #ffb347; }
.tag-apt { background: rgba(168, 85, 247, 0.1); color: #c084fc; }
.tag-ransom { background: rgba(236, 72, 153, 0.1); color: #f472b6; }
.tag-web { background: rgba(6, 182, 212, 0.1); color: #22d3ee; }
.tag-attack { background: rgba(255, 59, 48, 0.1); color: #ff6b6b; }
.tag-fix { background: rgba(50, 215, 75, 0.1); color: #32D74B; }
.tag-zero { background: rgba(191, 90, 242, 0.1); color: #BF5AF2; }
.tag-supply { background: rgba(255, 214, 10, 0.1); color: #FFD60A; }
.tag-cloud { background: rgba(10, 132, 255, 0.1); color: #0A84FF; }
.tag-phish { background: rgba(255, 149, 0, 0.1); color: #FF9500; }
.tag-browser { background: rgba(6, 182, 212, 0.1); color: #06b6d4; }
.tag-rce { background: rgba(255, 59, 48, 0.12); color: #FF3B30; }
.tag-default { background: rgba(255, 255, 255, 0.05); color: var(--pro-text-3); }

/* Feed card animation */
.feed-card-enter-active { animation: cardFadeIn 0.5s ease both; }
.feed-card-leave-active { animation: cardFadeOut 0.3s ease both; }
@keyframes cardFadeOut { to { opacity: 0; transform: translateY(-10px) scale(0.98); } }
.feed-card-move { transition: transform 0.4s ease; }

/* ═══ Intel Panel (Right) ═══ */
.intel-panel {
  display: flex;
  flex-direction: column;
  gap: 16px;
  position: sticky;
  top: calc(var(--header-h) + 20px);
  max-height: calc(100vh - var(--header-h) - 40px);
  overflow-y: auto;
  padding-right: 4px;
}
.intel-panel::-webkit-scrollbar { width: 4px; }
.intel-panel::-webkit-scrollbar-track { background: transparent; }
.intel-panel::-webkit-scrollbar-thumb { background: rgba(255, 255, 255, 0.08); border-radius: 2px; }

.intel-card {
  background: var(--pro-card);
  backdrop-filter: blur(16px);
  border: 1px solid var(--pro-border);
  border-radius: 12px;
  padding: 16px;
  transition: all 0.3s;
}
.intel-card:hover { border-color: rgba(16, 185, 129, 0.15); }

.intel-header {
  display: flex;
  align-items: center;
  gap: 8px;
  font-size: 12px;
  font-weight: 600;
  color: var(--pro-text);
  margin-bottom: 14px;
  padding-bottom: 10px;
  border-bottom: 1px solid var(--pro-border);
}
.intel-header svg { color: var(--pro-accent); opacity: 0.8; }
.live-tag {
  margin-left: auto;
  font-size: 9px;
  font-weight: 700;
  color: var(--risk-critical);
  background: rgba(255, 59, 48, 0.12);
  padding: 2px 6px;
  border-radius: 4px;
  animation: statusPulse 2s ease-in-out infinite;
}

/* Threat Gauge */
.gauge-container { text-align: center; }
.gauge-arc { max-width: 220px; margin: 0 auto; }
.gauge-arc svg { width: 100%; }
.gauge-fill { transition: stroke-dasharray 1s ease; }
.gauge-needle { transition: all 1s ease; }
.gauge-labels {
  display: flex;
  justify-content: space-between;
  font-size: 9px;
  color: var(--pro-text-3);
  padding: 4px 10px 0;
}
.gauge-value {
  margin-top: 8px;
  display: flex;
  flex-direction: column;
  align-items: center;
}
.gauge-num {
  font-size: 32px;
  font-weight: 800;
  font-family: 'SF Mono', monospace;
}
.gauge-num.gauge-critical { color: var(--risk-critical); }
.gauge-num.gauge-high { color: var(--risk-high); }
.gauge-num.gauge-medium { color: var(--risk-medium); }
.gauge-num.gauge-low { color: var(--risk-low); }
.gauge-text {
  font-size: 11px;
  font-weight: 600;
  letter-spacing: 0.1em;
  color: var(--pro-text-3);
}

/* CVE Ranking */
.cve-list { display: flex; flex-direction: column; gap: 8px; }
.cve-item {
  display: flex;
  align-items: center;
  gap: 10px;
  padding: 8px 10px;
  border-radius: 8px;
  background: rgba(255, 255, 255, 0.02);
  border: 1px solid transparent;
  transition: all 0.2s;
}
.cve-item:hover { background: rgba(255, 255, 255, 0.04); border-color: var(--pro-border); }
.cve-item.cve-critical { border-left: 2px solid var(--risk-critical); }
.cve-rank {
  font-size: 11px;
  font-weight: 700;
  color: var(--pro-text-3);
  font-family: 'SF Mono', monospace;
  width: 24px;
}
.cve-info { flex: 1; min-width: 0; }
.cve-id {
  display: block;
  font-size: 11px;
  font-weight: 600;
  color: var(--pro-text);
  font-family: 'SF Mono', monospace;
}
.cve-desc {
  font-size: 10px;
  color: var(--pro-text-3);
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}
.cve-score-bar {
  display: flex;
  align-items: center;
  gap: 6px;
  width: 80px;
}
.cve-score-fill {
  flex: 1;
  height: 4px;
  border-radius: 2px;
  transition: width 1s ease;
}
.cve-score-fill.score-critical { background: var(--risk-critical); }
.cve-score-fill.score-high { background: var(--risk-high); }
.cve-score-fill.score-medium { background: var(--risk-medium); }
.cve-score-fill.score-low { background: var(--risk-low); }
.cve-score-num {
  font-size: 11px;
  font-weight: 700;
  font-family: 'SF Mono', monospace;
  min-width: 24px;
  text-align: right;
}
.cve-score-num.score-critical { color: var(--risk-critical); }
.cve-score-num.score-high { color: var(--risk-high); }
.cve-score-num.score-medium { color: var(--risk-medium); }
.cve-score-num.score-low { color: var(--risk-low); }

/* Attack Map */
.map-container {
  border-radius: 8px;
  overflow: hidden;
  background: rgba(0, 0, 0, 0.2);
}
.world-map { width: 100%; display: block; }
.atk-line {
  stroke-dasharray: 8 4;
  animation: lineDash 2s linear infinite;
  animation-delay: var(--delay);
}
@keyframes lineDash {
  to { stroke-dashoffset: -24; }
}
.atk-dot {
  animation: dotPulse 2s ease-in-out infinite;
  animation-delay: var(--delay);
}
@keyframes dotPulse {
  0%, 100% { opacity: 1; }
  50% { opacity: 0.3; }
}

/* Source Distribution */
.source-bars { display: flex; flex-direction: column; gap: 10px; }
.source-bar-header {
  display: flex;
  justify-content: space-between;
  margin-bottom: 4px;
}
.source-name { font-size: 12px; color: var(--pro-text-2); }
.source-count { font-size: 11px; font-weight: 600; color: var(--pro-text); font-family: 'SF Mono', monospace; }
.source-bar-track {
  height: 4px;
  background: rgba(255, 255, 255, 0.04);
  border-radius: 2px;
  overflow: hidden;
}
.source-bar-fill {
  height: 100%;
  border-radius: 2px;
  transition: width 1s ease;
  box-shadow: 0 0 8px currentColor;
}

/* Event Stream */
.event-counter {
  margin-left: auto;
  font-size: 10px;
  font-weight: 700;
  color: var(--pro-accent);
  background: rgba(16, 185, 129, 0.1);
  padding: 1px 6px;
  border-radius: 4px;
}
.event-stream {
  max-height: 240px;
  overflow-y: auto;
}
.event-stream::-webkit-scrollbar { width: 3px; }
.event-stream::-webkit-scrollbar-thumb { background: rgba(255, 255, 255, 0.06); border-radius: 2px; }

.event-row {
  display: flex;
  align-items: flex-start;
  gap: 8px;
  padding: 6px 0;
  border-bottom: 1px solid rgba(255, 255, 255, 0.02);
  font-size: 11px;
}
.evt-time {
  font-family: 'SF Mono', monospace;
  color: var(--pro-text-3);
  flex-shrink: 0;
  width: 56px;
}
.evt-dot {
  width: 6px;
  height: 6px;
  border-radius: 50%;
  flex-shrink: 0;
  margin-top: 4px;
}
.evt-critical .evt-dot { background: var(--risk-critical); box-shadow: 0 0 6px rgba(255, 59, 48, 0.5); }
.evt-high .evt-dot { background: var(--risk-high); }
.evt-medium .evt-dot { background: var(--risk-medium); }
.evt-info .evt-dot { background: var(--risk-info); }
.evt-msg { color: var(--pro-text-2); line-height: 1.4; }
.evt-critical .evt-msg { color: var(--risk-critical); }

.event-item-enter-active { animation: eventSlideIn 0.3s ease; }
@keyframes eventSlideIn {
  from { opacity: 0; transform: translateX(-10px); }
  to { opacity: 1; transform: translateX(0); }
}

/* AI Stats */
.ai-accuracy {
  display: flex;
  align-items: center;
  gap: 16px;
}
.accuracy-ring {
  position: relative;
  width: 80px;
  height: 80px;
  flex-shrink: 0;
}
.accuracy-ring svg { width: 100%; height: 100%; }
.accuracy-fill { transition: stroke-dasharray 1s ease; }
.accuracy-num {
  position: absolute;
  inset: 0;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 16px;
  font-weight: 700;
  color: var(--pro-accent);
  font-family: 'SF Mono', monospace;
}
.accuracy-details { flex: 1; }
.acc-row {
  display: flex;
  justify-content: space-between;
  padding: 4px 0;
  font-size: 11px;
}
.acc-label { color: var(--pro-text-3); }
.acc-val { font-weight: 600; color: var(--pro-text-2); font-family: 'SF Mono', monospace; }
.acc-val.green { color: var(--pro-accent); }
.acc-val.amber { color: var(--pro-amber); }

/* ═══ Detail Drawer ═══ */
.drawer-overlay {
  position: fixed;
  inset: 0;
  background: rgba(0, 0, 0, 0.6);
  backdrop-filter: blur(4px);
  z-index: 1000;
  display: flex;
  justify-content: flex-end;
}
.drawer-panel {
  width: 520px;
  max-width: 90vw;
  height: 100vh;
  background: rgba(11, 16, 32, 0.98);
  backdrop-filter: blur(20px);
  border-left: 1px solid var(--pro-border);
  overflow-y: auto;
  box-shadow: -20px 0 60px rgba(0, 0, 0, 0.5);
}
.drawer-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 20px 24px;
  border-bottom: 1px solid var(--pro-border);
  position: sticky;
  top: 0;
  background: rgba(11, 16, 32, 0.95);
  backdrop-filter: blur(16px);
  z-index: 1;
}
.drawer-risk {
  padding: 4px 12px;
  border-radius: 6px;
  font-size: 11px;
  font-weight: 700;
  letter-spacing: 0.08em;
}
.drawer-risk.risk-critical { background: rgba(255, 59, 48, 0.15); color: var(--risk-critical); }
.drawer-risk.risk-high { background: rgba(255, 149, 0, 0.15); color: var(--risk-high); }
.drawer-risk.risk-medium { background: rgba(255, 214, 10, 0.12); color: var(--risk-medium); }
.drawer-close {
  background: none;
  border: none;
  color: var(--pro-text-3);
  cursor: pointer;
  padding: 4px;
  border-radius: 6px;
  transition: all 0.2s;
}
.drawer-close:hover { color: var(--pro-text); background: rgba(255, 255, 255, 0.05); }

.drawer-body { padding: 24px; }
.drawer-title {
  font-size: 20px;
  font-weight: 700;
  color: var(--pro-text);
  line-height: 1.5;
  margin: 0 0 12px;
}
.drawer-meta {
  display: flex;
  align-items: center;
  gap: 12px;
  font-size: 12px;
  color: var(--pro-text-3);
  margin-bottom: 20px;
  flex-wrap: wrap;
}
.drawer-cve {
  font-family: 'SF Mono', monospace;
  color: var(--risk-critical);
  background: rgba(255, 59, 48, 0.1);
  padding: 2px 6px;
  border-radius: 4px;
}

.drawer-score-section {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 12px;
  margin-bottom: 20px;
}
.drawer-score, .drawer-impact {
  padding: 14px;
  background: rgba(255, 255, 255, 0.02);
  border: 1px solid var(--pro-border);
  border-radius: 10px;
}
.drawer-score-label, .drawer-impact-label {
  display: block;
  font-size: 10px;
  color: var(--pro-text-3);
  text-transform: uppercase;
  letter-spacing: 0.08em;
  margin-bottom: 6px;
}
.drawer-score-value {
  font-size: 24px;
  font-weight: 800;
  font-family: 'SF Mono', monospace;
}
.drawer-score-value.score-critical { color: var(--risk-critical); }
.drawer-score-value.score-high { color: var(--risk-high); }
.drawer-score-value.score-medium { color: var(--risk-medium); }
.drawer-score-value.score-low { color: var(--risk-low); }
.drawer-impact-value {
  font-size: 13px;
  color: var(--pro-text-2);
  line-height: 1.5;
}

.drawer-section { margin-bottom: 20px; }
.drawer-section h4 {
  font-size: 12px;
  font-weight: 600;
  color: var(--pro-accent);
  text-transform: uppercase;
  letter-spacing: 0.08em;
  margin: 0 0 10px;
}
.drawer-section p {
  font-size: 13px;
  line-height: 1.7;
  color: var(--pro-text-2);
  margin: 0;
}
.drawer-tags { display: flex; gap: 6px; flex-wrap: wrap; }
.drawer-chain { display: flex; flex-direction: column; gap: 0; }
.chain-node {
  display: flex;
  align-items: center;
  gap: 10px;
  padding: 8px 0;
  position: relative;
  font-size: 13px;
  color: var(--pro-text-2);
}
.chain-dot {
  width: 10px;
  height: 10px;
  border-radius: 50%;
  background: var(--pro-accent);
  flex-shrink: 0;
  box-shadow: 0 0 8px rgba(16, 185, 129, 0.4);
}
.chain-line {
  position: absolute;
  left: 4px;
  top: 100%;
  width: 2px;
  height: 16px;
  background: rgba(16, 185, 129, 0.2);
}
.drawer-actions {
  list-style: none;
  padding: 0;
  margin: 0;
}
.drawer-actions li {
  padding: 8px 0;
  padding-left: 16px;
  position: relative;
  font-size: 13px;
  color: var(--pro-text-2);
  border-bottom: 1px solid rgba(255, 255, 255, 0.02);
}
.drawer-actions li::before {
  content: '';
  position: absolute;
  left: 0;
  top: 14px;
  width: 6px;
  height: 6px;
  border-radius: 50%;
  background: var(--pro-accent);
}

/* Drawer transitions */
.drawer-enter-active { transition: opacity 0.3s; }
.drawer-enter-active .drawer-panel { transition: transform 0.35s cubic-bezier(0.25, 0.46, 0.45, 0.94); }
.drawer-leave-active { transition: opacity 0.25s; }
.drawer-leave-active .drawer-panel { transition: transform 0.25s ease; }
.drawer-enter-from { opacity: 0; }
.drawer-enter-from .drawer-panel { transform: translateX(100%); }
.drawer-leave-to { opacity: 0; }
.drawer-leave-to .drawer-panel { transform: translateX(100%); }

/* ═══ AI Chat Widget ═══ */
.ai-chat-widget {
  position: fixed;
  bottom: 24px;
  right: 24px;
  width: 380px;
  max-height: 500px;
  background: rgba(11, 16, 32, 0.98);
  backdrop-filter: blur(20px);
  border: 1px solid var(--pro-border);
  border-radius: 16px;
  z-index: 900;
  display: flex;
  flex-direction: column;
  box-shadow: 0 20px 60px rgba(0, 0, 0, 0.5);
  overflow: hidden;
}
.chat-header {
  display: flex;
  align-items: center;
  gap: 10px;
  padding: 14px 16px;
  border-bottom: 1px solid var(--pro-border);
}
.chat-avatar {
  width: 32px;
  height: 32px;
  border-radius: 8px;
  background: rgba(16, 185, 129, 0.1);
  border: 1px solid rgba(16, 185, 129, 0.2);
  display: flex;
  align-items: center;
  justify-content: center;
  color: var(--pro-accent);
}
.chat-info { flex: 1; }
.chat-name { font-size: 13px; font-weight: 600; color: var(--pro-text); display: block; }
.chat-status { font-size: 10px; color: var(--pro-accent); }
.chat-close {
  background: none;
  border: none;
  color: var(--pro-text-3);
  cursor: pointer;
  padding: 4px;
  border-radius: 4px;
}
.chat-close:hover { color: var(--pro-text); }

.chat-messages {
  flex: 1;
  padding: 14px;
  overflow-y: auto;
  max-height: 300px;
  display: flex;
  flex-direction: column;
  gap: 10px;
}
.chat-msg { display: flex; }
.chat-msg.user { justify-content: flex-end; }
.msg-bubble {
  max-width: 85%;
  padding: 10px 14px;
  border-radius: 12px;
  font-size: 12.5px;
  line-height: 1.5;
}
.chat-msg.assistant .msg-bubble {
  background: rgba(255, 255, 255, 0.04);
  border: 1px solid var(--pro-border);
  color: var(--pro-text-2);
}
.chat-msg.user .msg-bubble {
  background: linear-gradient(135deg, rgba(16, 185, 129, 0.2), rgba(6, 182, 212, 0.15));
  border: 1px solid rgba(16, 185, 129, 0.2);
  color: var(--pro-text);
}

.chat-input-area {
  display: flex;
  gap: 8px;
  padding: 12px 14px;
  border-top: 1px solid var(--pro-border);
}
.chat-input {
  flex: 1;
  background: rgba(255, 255, 255, 0.03);
  border: 1px solid var(--pro-border);
  border-radius: 10px;
  padding: 8px 14px;
  color: var(--pro-text);
  font-size: 12.5px;
  outline: none;
  transition: border-color 0.2s;
}
.chat-input:focus { border-color: var(--pro-accent); }
.chat-input::placeholder { color: var(--pro-text-3); }
.chat-send {
  width: 36px;
  height: 36px;
  border-radius: 10px;
  border: none;
  background: linear-gradient(135deg, var(--pro-accent), var(--pro-blue));
  color: #fff;
  cursor: pointer;
  display: flex;
  align-items: center;
  justify-content: center;
  transition: all 0.2s;
}
.chat-send:hover { transform: scale(1.05); box-shadow: 0 4px 12px rgba(16, 185, 129, 0.3); }

.chat-suggestions {
  display: flex;
  gap: 6px;
  padding: 8px 14px 12px;
  flex-wrap: wrap;
}
.chat-sug {
  padding: 4px 10px;
  border-radius: 12px;
  font-size: 10px;
  color: var(--pro-text-3);
  background: rgba(255, 255, 255, 0.03);
  border: 1px solid var(--pro-border);
  cursor: pointer;
  transition: all 0.2s;
}
.chat-sug:hover { color: var(--pro-accent); border-color: rgba(16, 185, 129, 0.3); }

/* Chat transitions */
.chat-enter-active { transition: all 0.35s cubic-bezier(0.25, 0.46, 0.45, 0.94); }
.chat-leave-active { transition: all 0.25s ease; }
.chat-enter-from { opacity: 0; transform: translateY(20px) scale(0.95); }
.chat-leave-to { opacity: 0; transform: translateY(10px) scale(0.98); }

/* AI Chat Toggle */
.ai-chat-toggle {
  position: fixed;
  bottom: 24px;
  right: 24px;
  width: 52px;
  height: 52px;
  border-radius: 16px;
  border: 1px solid rgba(16, 185, 129, 0.3);
  background: rgba(16, 185, 129, 0.1);
  backdrop-filter: blur(16px);
  color: var(--pro-accent);
  cursor: pointer;
  display: flex;
  align-items: center;
  justify-content: center;
  z-index: 900;
  transition: all 0.3s;
}
.ai-chat-toggle:hover {
  background: rgba(16, 185, 129, 0.2);
  border-color: rgba(16, 185, 129, 0.5);
  box-shadow: 0 0 30px rgba(16, 185, 129, 0.2);
  transform: scale(1.05);
}
.toggle-pulse {
  position: absolute;
  inset: -4px;
  border-radius: 20px;
  border: 1px solid rgba(16, 185, 129, 0.3);
  animation: togglePulse 2s ease-in-out infinite;
}
@keyframes togglePulse {
  0%, 100% { opacity: 0; transform: scale(1); }
  50% { opacity: 1; transform: scale(1.15); }
}

/* ═══ Mouse Glow Effect ═══ */
.cyber-pro::after {
  content: '';
  position: fixed;
  width: 600px;
  height: 600px;
  border-radius: 50%;
  background: radial-gradient(circle, rgba(16, 185, 129, 0.04), transparent 70%);
  left: var(--mouse-x, -300px);
  top: var(--mouse-y, -300px);
  transform: translate(-50%, -50%);
  pointer-events: none;
  z-index: 0;
}

/* ═══ Responsive ═══ */
@media (max-width: 1200px) {
  .pro-body { grid-template-columns: 1fr 280px; }
  .soc-metrics { gap: 12px; }
  .metric-value { font-size: 15px; }
}
@media (max-width: 900px) {
  .pro-sidebar { transform: translateX(-100%); }
  .pro-main { margin-left: 0; }
  .pro-body { grid-template-columns: 1fr; }
  .intel-panel { position: static; max-height: none; }
  .soc-header { flex-wrap: wrap; height: auto; padding: 12px 16px; gap: 12px; }
  .soc-metrics { flex-wrap: wrap; }
  .ai-chat-widget { width: calc(100vw - 32px); right: 16px; bottom: 16px; }
}
</style>
