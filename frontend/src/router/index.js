import { createRouter, createWebHistory } from 'vue-router'

const routes = [
  {
    path: '/',
    name: 'Home',
    component: () => import('../views/Home.vue'),
    meta: { requiresAuth: true },
  },
  {
    path: '/daily',
    name: 'Daily',
    component: () => import('../views/Daily.vue'),
    meta: { requiresAuth: true },
  },
  {
    path: '/ai-news',
    name: 'AiNews',
    component: () => import('../views/AiNews.vue'),
    meta: { requiresAuth: true },
  },
  {
    path: '/daily/:date',
    name: 'DailyDate',
    component: () => import('../views/Daily.vue'),
    meta: { requiresAuth: true },
  },
  {
    path: '/login',
    name: 'Login',
    component: () => import('../views/Login.vue'),
  },
  {
    path: '/user',
    name: 'User',
    component: () => import('../views/User.vue'),
    meta: { requiresAuth: true },
  },
  {
    path: '/admin',
    name: 'Admin',
    component: () => import('../views/Admin.vue'),
    meta: { requiresAuth: true },
  },
  {
    path: '/pro',
    name: 'CyberWatchPro',
    component: () => import('../views/CyberWatchPro.vue'),
    meta: { requiresAuth: true },
  },
]

const router = createRouter({
  history: createWebHistory(),
  routes,
})

router.beforeEach((to, from, next) => {
  const token = localStorage.getItem('token')
  if (to.meta.requiresAuth && !token) {
    next('/login')
  } else if (to.path === '/login' && token) {
    next('/')
  } else {
    next()
  }
})

export default router
