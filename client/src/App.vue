<template>
  <div class="app" :class="{ 'sidebar-collapsed': !isMobile && collapsed }">
    <div
      v-if="isMobile && mobileOpen"
      class="sidebar-backdrop"
      @click="closeSidebar"
    ></div>

    <aside
      class="sidebar"
      :class="{ rail: isRail, overlay: isMobile && mobileOpen }"
      :aria-label="t('nav.companyName')"
    >
      <div class="sidebar-header">
        <div class="logo" :title="t('nav.companyName')">
          <h1>{{ t('nav.companyName') }}</h1>
          <span class="subtitle">{{ t('nav.subtitle') }}</span>
        </div>
        <button
          class="sidebar-toggle"
          type="button"
          :aria-label="isRail ? 'Expand sidebar' : 'Collapse sidebar'"
          :title="isRail ? 'Expand sidebar' : 'Collapse sidebar'"
          :aria-expanded="!isRail"
          aria-controls="sidebar-nav"
          @click="toggleSidebar"
        >
          <svg
            viewBox="0 0 20 20"
            fill="none"
            stroke="currentColor"
            stroke-width="1.5"
            stroke-linecap="round"
            stroke-linejoin="round"
            aria-hidden="true"
          >
            <rect x="3" y="4" width="14" height="12" rx="1.5" />
            <path d="M8 4v12" />
            <path v-if="isRail" d="M11 8.5l1.5 1.5L11 11.5" />
            <path v-else d="M13 8.5L11.5 10l1.5 1.5" />
          </svg>
        </button>
      </div>
      <nav id="sidebar-nav" class="nav-tabs">
        <router-link
          to="/"
          :class="{ active: $route.path === '/' }"
          @click="closeSidebar"
          :title="isRail ? t('nav.overview') : null"
          :aria-label="t('nav.overview')"
        >
          <svg
            class="nav-icon"
            viewBox="0 0 20 20"
            fill="none"
            stroke="currentColor"
            stroke-width="1.5"
            stroke-linecap="round"
            stroke-linejoin="round"
            aria-hidden="true"
          >
            <path
              d="M3 10.5L10 4l7 6.5V16a1 1 0 01-1 1h-3v-5H7v5H4a1 1 0 01-1-1v-5.5z"
            />
          </svg>
          <span class="nav-label">{{ t('nav.overview') }}</span>
        </router-link>
        <router-link
          to="/inventory"
          :class="{ active: $route.path === '/inventory' }"
          @click="closeSidebar"
          :title="isRail ? t('nav.inventory') : null"
          :aria-label="t('nav.inventory')"
        >
          <svg
            class="nav-icon"
            viewBox="0 0 20 20"
            fill="none"
            stroke="currentColor"
            stroke-width="1.5"
            stroke-linecap="round"
            stroke-linejoin="round"
            aria-hidden="true"
          >
            <path d="M3 6l7-3 7 3v8l-7 3-7-3V6z" />
            <path d="M3 6l7 3 7-3M10 9v8" />
          </svg>
          <span class="nav-label">{{ t('nav.inventory') }}</span>
        </router-link>
        <router-link
          to="/orders"
          :class="{ active: $route.path === '/orders' }"
          @click="closeSidebar"
          :title="isRail ? t('nav.orders') : null"
          :aria-label="t('nav.orders')"
        >
          <svg
            class="nav-icon"
            viewBox="0 0 20 20"
            fill="none"
            stroke="currentColor"
            stroke-width="1.5"
            stroke-linecap="round"
            stroke-linejoin="round"
            aria-hidden="true"
          >
            <path
              d="M6 3h8a1 1 0 011 1v13l-2.5-1.5L10 17l-2.5-1.5L5 17V4a1 1 0 011-1z"
            />
            <path d="M8 7h4M8 10h4" />
          </svg>
          <span class="nav-label">{{ t('nav.orders') }}</span>
        </router-link>
        <router-link
          to="/spending"
          :class="{ active: $route.path === '/spending' }"
          @click="closeSidebar"
          :title="isRail ? t('nav.finance') : null"
          :aria-label="t('nav.finance')"
        >
          <svg
            class="nav-icon"
            viewBox="0 0 20 20"
            fill="none"
            stroke="currentColor"
            stroke-width="1.5"
            stroke-linecap="round"
            stroke-linejoin="round"
            aria-hidden="true"
          >
            <rect x="3" y="5" width="14" height="10" rx="1.5" />
            <circle cx="10" cy="10" r="2" />
          </svg>
          <span class="nav-label">{{ t('nav.finance') }}</span>
        </router-link>
        <router-link
          to="/demand"
          :class="{ active: $route.path === '/demand' }"
          @click="closeSidebar"
          :title="isRail ? t('nav.demandForecast') : null"
          :aria-label="t('nav.demandForecast')"
        >
          <svg
            class="nav-icon"
            viewBox="0 0 20 20"
            fill="none"
            stroke="currentColor"
            stroke-width="1.5"
            stroke-linecap="round"
            stroke-linejoin="round"
            aria-hidden="true"
          >
            <path d="M3 15l4-5 3 3 6-7" />
            <path d="M12 6h4v4" />
          </svg>
          <span class="nav-label">{{ t('nav.demandForecast') }}</span>
        </router-link>
        <router-link
          to="/reports"
          :class="{ active: $route.path === '/reports' }"
          @click="closeSidebar"
          :title="isRail ? t('nav.reports') : null"
          :aria-label="t('nav.reports')"
        >
          <svg
            class="nav-icon"
            viewBox="0 0 20 20"
            fill="none"
            stroke="currentColor"
            stroke-width="1.5"
            stroke-linecap="round"
            stroke-linejoin="round"
            aria-hidden="true"
          >
            <path d="M6 3h6l4 4v9a1 1 0 01-1 1H6a1 1 0 01-1-1V4a1 1 0 011-1z" />
            <path d="M12 3v4h4M8 11h4M8 14h4" />
          </svg>
          <span class="nav-label">{{ t('nav.reports') }}</span>
        </router-link>
        <router-link
          to="/restocking"
          :class="{ active: $route.path === '/restocking' }"
          @click="closeSidebar"
          :title="isRail ? 'Restocking' : null"
          :aria-label="'Restocking'"
        >
          <svg
            class="nav-icon"
            viewBox="0 0 20 20"
            fill="none"
            stroke="currentColor"
            stroke-width="1.5"
            stroke-linecap="round"
            stroke-linejoin="round"
            aria-hidden="true"
          >
            <path d="M4 10a6 6 0 0110.5-4M16 10a6 6 0 01-10.5 4" />
            <path d="M15 3v3h-3M5 17v-3h3" />
          </svg>
          <span class="nav-label">Restocking</span>
        </router-link>
        <router-link
          to="/backlog"
          :class="{ active: $route.path === '/backlog' }"
          @click="closeSidebar"
          :title="isRail ? t('nav.backlog') : null"
          :aria-label="t('nav.backlog')"
        >
          <svg
            class="nav-icon"
            viewBox="0 0 20 20"
            fill="none"
            stroke="currentColor"
            stroke-width="1.5"
            stroke-linecap="round"
            stroke-linejoin="round"
            aria-hidden="true"
          >
            <path d="M4 5h12M4 10h12M4 15h8" />
          </svg>
          <span class="nav-label">{{ t('nav.backlog') }}</span>
        </router-link>
      </nav>
      <div class="sidebar-footer">
        <LanguageSwitcher />
        <ProfileMenu
          @show-profile-details="showProfileDetails = true"
          @show-tasks="showTasks = true"
        />
      </div>
    </aside>

    <div class="content-area">
      <FilterBar />
      <main class="main-content">
        <router-view />
      </main>
    </div>

    <ProfileDetailsModal
      :is-open="showProfileDetails"
      @close="showProfileDetails = false"
    />

    <TasksModal
      :is-open="showTasks"
      :tasks="tasks"
      @close="showTasks = false"
      @add-task="addTask"
      @delete-task="deleteTask"
      @toggle-task="toggleTask"
    />
  </div>
</template>

<script>
import { ref, onMounted, onUnmounted, computed, watch } from 'vue'
import { api } from './api'
import { useAuth } from './composables/useAuth'
import { useI18n } from './composables/useI18n'
import FilterBar from './components/FilterBar.vue'
import ProfileMenu from './components/ProfileMenu.vue'
import ProfileDetailsModal from './components/ProfileDetailsModal.vue'
import TasksModal from './components/TasksModal.vue'
import LanguageSwitcher from './components/LanguageSwitcher.vue'

export default {
  name: 'App',
  components: {
    FilterBar,
    ProfileMenu,
    ProfileDetailsModal,
    TasksModal,
    LanguageSwitcher,
  },
  setup() {
    const { currentUser } = useAuth()
    const { t } = useI18n()
    const showProfileDetails = ref(false)
    const showTasks = ref(false)

    // Desktop: persisted collapsed state. Small screens: rail by default, overlay when mobileOpen.
    const STORAGE_KEY = 'sidebarCollapsed'
    const readCollapsed = () => {
      try {
        return window.localStorage.getItem(STORAGE_KEY) === 'true'
      } catch (err) {
        return false
      }
    }
    const collapsed = ref(readCollapsed())
    watch(collapsed, (value) => {
      try {
        window.localStorage.setItem(STORAGE_KEY, String(value))
      } catch (err) {
        // Storage unavailable (private mode, quota); state stays in memory only
      }
    })

    const mobileQuery =
      typeof window !== 'undefined' && window.matchMedia
        ? window.matchMedia('(max-width: 899px)')
        : null
    const isMobile = ref(mobileQuery ? mobileQuery.matches : false)
    const mobileOpen = ref(false)
    const onMediaChange = (e) => {
      isMobile.value = e.matches
      mobileOpen.value = false
    }

    const isRail = computed(() =>
      isMobile.value ? !mobileOpen.value : collapsed.value,
    )
    const toggleSidebar = () => {
      if (isMobile.value) mobileOpen.value = !mobileOpen.value
      else collapsed.value = !collapsed.value
    }
    // Used by nav links and backdrop: only affects the small-screen overlay
    const closeSidebar = () => {
      mobileOpen.value = false
    }
    const onKeydown = (e) => {
      if (e.key === 'Escape' && mobileOpen.value) mobileOpen.value = false
    }
    const apiTasks = ref([])

    // Merge mock tasks from currentUser with API tasks
    const tasks = computed(() => {
      return [...currentUser.value.tasks, ...apiTasks.value]
    })

    const loadTasks = async () => {
      try {
        apiTasks.value = await api.getTasks()
      } catch (err) {
        console.error('Failed to load tasks:', err)
      }
    }

    const addTask = async (taskData) => {
      try {
        const newTask = await api.createTask(taskData)
        // Add new task to the beginning of the array
        apiTasks.value.unshift(newTask)
      } catch (err) {
        console.error('Failed to add task:', err)
      }
    }

    const deleteTask = async (taskId) => {
      try {
        // Check if it's a mock task (from currentUser)
        const isMockTask = currentUser.value.tasks.some((t) => t.id === taskId)

        if (isMockTask) {
          // Remove from mock tasks
          const index = currentUser.value.tasks.findIndex(
            (t) => t.id === taskId,
          )
          if (index !== -1) {
            currentUser.value.tasks.splice(index, 1)
          }
        } else {
          // Remove from API tasks
          await api.deleteTask(taskId)
          apiTasks.value = apiTasks.value.filter((t) => t.id !== taskId)
        }
      } catch (err) {
        console.error('Failed to delete task:', err)
      }
    }

    const toggleTask = async (taskId) => {
      try {
        // Check if it's a mock task (from currentUser)
        const mockTask = currentUser.value.tasks.find((t) => t.id === taskId)

        if (mockTask) {
          // Toggle mock task status
          mockTask.status =
            mockTask.status === 'pending' ? 'completed' : 'pending'
        } else {
          // Toggle API task
          const updatedTask = await api.toggleTask(taskId)
          const index = apiTasks.value.findIndex((t) => t.id === taskId)
          if (index !== -1) {
            apiTasks.value[index] = updatedTask
          }
        }
      } catch (err) {
        console.error('Failed to toggle task:', err)
      }
    }

    onMounted(() => {
      loadTasks()
      if (mobileQuery) mobileQuery.addEventListener('change', onMediaChange)
      window.addEventListener('keydown', onKeydown)
    })
    onUnmounted(() => {
      if (mobileQuery) mobileQuery.removeEventListener('change', onMediaChange)
      window.removeEventListener('keydown', onKeydown)
    })

    return {
      t,
      showProfileDetails,
      showTasks,
      isMobile,
      mobileOpen,
      collapsed,
      isRail,
      toggleSidebar,
      closeSidebar,
      tasks,
      addTask,
      deleteTask,
      toggleTask,
    }
  },
}
</script>

<style>
:root {
  /* Spacing scale (4px base) */
  --space-1: 4px;
  --space-2: 8px;
  --space-3: 12px;
  --space-4: 16px;
  --space-6: 24px;
  --space-8: 32px;

  /* Radii */
  --radius-card: 8px;
  --radius-control: 6px;

  /* Theme: ivory/ink/clay, light-first. Status colors (green, blue, amber, red) only where they carry meaning. */
  /* Colors */
  --color-bg: #faf9f5;
  --color-surface: #ffffff;
  --color-hover: #f0eee6;
  --color-row-hover: #f7f6f0;
  --color-text: #141413;
  --color-text-strong: #141413;
  --color-text-muted: #5e5d59;
  --color-text-subtle: #87867f;
  --color-border: #e8e6dc;
  --color-border-strong: #d1cfc5;
  --color-accent: #d97757; /* clay: primary actions, active nav */
  --color-accent-hover: #c6613f; /* darker clay: hover/focus */
  --color-accent-text: #c6613f; /* clay used as text/links on light bg */
  --color-accent-on: #141413; /* text on clay buttons (ink: white on clay fails contrast) */
  --color-accent-tint: #f8ebe4;
  --color-success: #788c5d;
  --color-success-text: #4d5b36;
  --color-success-tint: #eaefdf;
  --color-info: #6a9bcc;
  --color-info-text: #2f5f8f;
  --color-info-tint: #e6eff8;
  --color-warning: #c28a2e;
  --color-warning-text: #8a5a12;
  --color-warning-tint: #f8edd6;
  --color-danger: #b8473a;
  --color-danger-text: #92281e;
  --color-danger-tint: #f7e3e0;

  /* Shadows */
  --shadow-card: 0 1px 2px rgba(20, 20, 19, 0.04);
  --shadow-hover: 0 4px 12px rgba(20, 20, 19, 0.07);

  /* Fonts */
  --font-sans:
    -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Helvetica Neue',
    Arial, sans-serif;
  --font-serif: Georgia, 'Times New Roman', Times, serif;
  --font-mono: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;

  /* Type scale */
  --font-page-title: 1.5rem;
  --font-card-title: 1rem;
  --font-body: 0.875rem;
  --font-label: 0.75rem;

  /* Layout */
  --sidebar-width: 240px;
  --sidebar-width-collapsed: 72px;
  --sidebar-transition: 200ms ease;
  --mobile-bar-height: 56px;
  --z-sidebar: 100;
  --z-sticky: 90;
}

* {
  margin: 0;
  padding: 0;
  box-sizing: border-box;
}

body {
  font-family: var(--font-sans);
  background: var(--color-bg);
  color: var(--color-text);
  font-size: var(--font-body);
  -webkit-font-smoothing: antialiased;
  -moz-osx-font-smoothing: grayscale;
}

/* Keyboard focus */
:focus-visible {
  outline: 2px solid var(--color-accent-hover);
  outline-offset: 2px;
}

button:disabled,
.btn:disabled {
  opacity: 0.5;
  cursor: not-allowed;
}

/* Buttons: one primary, one secondary */
.btn,
.btn-primary,
.btn-secondary {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: var(--space-2);
  padding: var(--space-2) var(--space-4);
  border-radius: var(--radius-control);
  font-family: inherit;
  font-size: var(--font-body);
  font-weight: 500;
  cursor: pointer;
  transition:
    background-color 0.15s ease,
    border-color 0.15s ease;
}

.btn-primary {
  background: var(--color-accent);
  border: 1px solid var(--color-accent);
  color: var(--color-accent-on);
}

.btn-primary:hover:not(:disabled) {
  background: var(--color-accent-hover);
  border-color: var(--color-accent-hover);
}

.btn-secondary {
  background: var(--color-surface);
  border: 1px solid var(--color-border-strong);
  color: var(--color-text);
}

.btn-secondary:hover:not(:disabled) {
  background: var(--color-hover);
}

/* Layout */
.app {
  min-height: 100vh;
}

.sidebar {
  position: fixed;
  top: 0;
  left: 0;
  bottom: 0;
  width: var(--sidebar-width);
  transition:
    width var(--sidebar-transition),
    padding var(--sidebar-transition);
  display: flex;
  flex-direction: column;
  gap: var(--space-6);
  padding: var(--space-6) var(--space-4) var(--space-4);
  background: var(--color-bg);
  border-right: 1px solid var(--color-border);
  z-index: var(
    --z-sidebar
  ); /* below modals (1000+), dropdowns stay inside this stacking context */
}

.logo {
  display: flex;
  flex-direction: column;
  gap: var(--space-1);
  padding: 0 var(--space-2);
}

.logo h1 {
  font-size: 1.25rem;
  font-weight: 700;
  color: var(--color-text-strong);
  letter-spacing: 0;
  font-family: var(--font-serif);
}

.subtitle {
  font-size: var(--font-label);
  color: var(--color-text-muted);
}

.nav-tabs {
  display: flex;
  flex-direction: column;
  gap: var(--space-1);
  flex: 1;
  min-height: 0;
  overflow-y: auto;
}

.nav-tabs a {
  position: relative;
  display: flex;
  align-items: center;
  gap: var(--space-3);
  padding: var(--space-2) var(--space-3);
  color: var(--color-text-muted);
  text-decoration: none;
  font-weight: 500;
  font-size: var(--font-body);
  border-radius: var(--radius-control);
  transition:
    color 0.15s ease,
    background-color 0.15s ease;
}

.nav-icon {
  width: 20px;
  height: 20px;
  flex-shrink: 0;
}

.nav-tabs a:hover {
  color: var(--color-text-strong);
  background: var(--color-hover);
}

.nav-tabs a.active {
  color: var(--color-text-strong);
  background: var(--color-accent-tint);
}

.nav-tabs a.active::before {
  content: '';
  position: absolute;
  left: 0;
  top: var(--space-1);
  bottom: var(--space-1);
  width: 3px;
  border-radius: 0 3px 3px 0;
  background: var(--color-accent);
}

.sidebar-footer {
  display: flex;
  flex-direction: column;
  gap: var(--space-2);
  padding-top: var(--space-4);
  border-top: 1px solid var(--color-border);
}

.sidebar-footer .language-switcher .language-button,
.sidebar-footer .profile-menu .profile-button {
  width: 100%;
}

.content-area {
  margin-left: var(--sidebar-width);
  min-width: 0;
  transition: margin-left var(--sidebar-transition);
}

.app.sidebar-collapsed .content-area {
  margin-left: var(--sidebar-width-collapsed);
}

.sidebar-header {
  display: flex;
  align-items: flex-start;
  justify-content: space-between;
  gap: var(--space-2);
}

.sidebar-toggle {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  flex-shrink: 0;
  width: 32px;
  height: 32px;
  background: var(--color-surface);
  border: 1px solid var(--color-border);
  border-radius: var(--radius-control);
  color: var(--color-text-muted);
  cursor: pointer;
}

.sidebar-toggle:hover {
  color: var(--color-text-strong);
  background: var(--color-hover);
}

.sidebar-toggle svg {
  width: 18px;
  height: 18px;
}

.nav-label {
  white-space: nowrap;
}

/* Icons-only rail: labels stay in the DOM for screen readers */
.sidebar.rail {
  width: var(--sidebar-width-collapsed);
  padding-left: var(--space-3);
  padding-right: var(--space-3);
}

.sidebar.rail .sidebar-header {
  justify-content: center;
}

.sidebar.rail .logo,
.sidebar.rail .nav-label,
.sidebar.rail .profile-name,
.sidebar.rail .language-label {
  position: absolute;
  width: 1px;
  height: 1px;
  margin: -1px;
  padding: 0;
  overflow: hidden;
  clip: rect(0 0 0 0);
  white-space: nowrap;
  border: 0;
}

.sidebar.rail .nav-tabs a {
  justify-content: center;
  padding-left: 0;
  padding-right: 0;
}

.sidebar.rail .sidebar-footer .language-button,
.sidebar.rail .sidebar-footer .profile-button {
  justify-content: center;
  padding-left: 0;
  padding-right: 0;
}

.sidebar.rail .sidebar-footer .chevron {
  display: none;
}

/* Dropdowns open to the right of the rail, bottom-aligned, over the content */
.sidebar.rail .sidebar-footer .dropdown-menu {
  bottom: 0;
  left: calc(100% + var(--space-2));
  min-width: 200px;
}

.sidebar.rail .sidebar-footer .profile-menu .dropdown-menu {
  min-width: 240px;
}

@media (prefers-reduced-motion: reduce) {
  .sidebar,
  .content-area {
    transition: none;
  }
}

.main-content {
  max-width: 1600px;
  width: 100%;
  margin: 0 auto;
  padding: var(--space-6) var(--space-8);
}

.sidebar-backdrop {
  display: none;
}

@media (max-width: 899px) {
  /* Rail is always fixed on the left; expanding overlays the content */
  .sidebar.overlay {
    z-index: calc(var(--z-sidebar) + 10);
    box-shadow: var(--shadow-hover);
  }

  .sidebar-backdrop {
    display: block;
    position: fixed;
    inset: 0;
    background: rgba(20, 20, 19, 0.4);
    z-index: calc(var(--z-sidebar) + 5);
  }

  .content-area,
  .app.sidebar-collapsed .content-area {
    margin-left: var(--sidebar-width-collapsed);
  }

  .main-content {
    padding: var(--space-4);
  }
}

/* Page header */
.page-header {
  margin-bottom: var(--space-6);
}

.page-header h2 {
  font-size: var(--font-page-title);
  font-weight: 400;
  font-family: var(--font-serif);
  color: var(--color-text-strong);
  margin-bottom: var(--space-1);
  letter-spacing: 0;
}

.page-header p {
  color: var(--color-text-muted);
  font-size: var(--font-body);
}

/* Stat cards */
.stats-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(240px, 1fr));
  gap: var(--space-4);
  margin-bottom: var(--space-6);
}

.stat-card {
  background: var(--color-surface);
  padding: var(--space-4);
  border-radius: var(--radius-card);
  border: 1px solid var(--color-border);
  box-shadow: var(--shadow-card);
  transition:
    border-color 0.15s ease,
    box-shadow 0.15s ease;
}

.stat-card:hover {
  border-color: var(--color-border-strong);
  box-shadow: var(--shadow-hover);
}

.stat-label {
  color: var(--color-text-muted);
  font-size: var(--font-label);
  font-weight: 600;
  text-transform: uppercase;
  letter-spacing: 0.05em;
  margin-bottom: var(--space-2);
}

.stat-value {
  font-size: 2rem;
  font-weight: 700;
  color: var(--color-text-strong);
  letter-spacing: -0.025em;
  font-variant-numeric: tabular-nums;
}

.stat-card.warning .stat-value {
  color: var(--color-warning);
}

.stat-card.success .stat-value {
  color: var(--color-success-text);
}

.stat-card.danger .stat-value {
  color: var(--color-danger);
}

.stat-card.info .stat-value {
  color: var(--color-accent-text);
}

/* Cards */
.card {
  background: var(--color-surface);
  border-radius: var(--radius-card);
  padding: var(--space-4);
  border: 1px solid var(--color-border);
  box-shadow: var(--shadow-card);
  margin-bottom: var(--space-4);
  transition:
    border-color 0.15s ease,
    box-shadow 0.15s ease;
}

.card:hover {
  box-shadow: var(--shadow-hover);
}

.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: var(--space-4);
  padding-bottom: var(--space-3);
  border-bottom: 1px solid var(--color-border);
}

.card-title {
  font-size: var(--font-card-title);
  font-weight: 600;
  color: var(--color-text-strong);
  letter-spacing: -0.01em;
}

/* Tables */
.table-container {
  overflow-x: auto;
}

table {
  width: 100%;
  border-collapse: collapse;
}

thead {
  background: var(--color-bg);
  border-top: 1px solid var(--color-border);
  border-bottom: 1px solid var(--color-border);
}

th {
  text-align: left;
  padding: var(--space-2) var(--space-3);
  height: 40px;
  font-weight: 600;
  color: var(--color-text-muted);
  font-size: var(--font-label);
  text-transform: uppercase;
  letter-spacing: 0.05em;
}

td {
  padding: var(--space-2) var(--space-3);
  height: 44px;
  border-top: 1px solid var(--color-hover);
  color: var(--color-text);
  font-size: var(--font-body);
}

tbody tr {
  transition: background-color 0.15s ease;
}

tbody tr:hover {
  background: var(--color-row-hover);
}

.badge {
  display: inline-block;
  padding: var(--space-1) var(--space-2);
  border-radius: var(--radius-control);
  font-size: var(--font-label);
  font-weight: 600;
  text-transform: uppercase;
  letter-spacing: 0.025em;
}

.badge.success {
  background: var(--color-success-tint);
  color: var(--color-success-text);
}

.badge.warning {
  background: var(--color-warning-tint);
  color: var(--color-warning-text);
}

.badge.danger {
  background: var(--color-danger-tint);
  color: var(--color-danger-text);
}

.badge.info {
  background: var(--color-info-tint);
  color: var(--color-info-text);
}

.badge.increasing {
  background: var(--color-success-tint);
  color: var(--color-success-text);
}

.badge.decreasing {
  background: var(--color-danger-tint);
  color: var(--color-danger-text);
}

.badge.stable {
  background: var(--color-info-tint);
  color: var(--color-info-text);
}

.badge.high {
  background: var(--color-danger-tint);
  color: var(--color-danger-text);
}

.badge.medium {
  background: var(--color-warning-tint);
  color: var(--color-warning-text);
}

.badge.low {
  background: var(--color-info-tint);
  color: var(--color-info-text);
}

.loading {
  text-align: center;
  padding: var(--space-8);
  color: var(--color-text-muted);
  font-size: var(--font-body);
}

.error {
  background: var(--color-danger-tint);
  border: 1px solid var(--color-danger);
  color: var(--color-danger-text);
  padding: var(--space-4);
  border-radius: var(--radius-card);
  margin: var(--space-4) 0;
  font-size: var(--font-body);
}
</style>
