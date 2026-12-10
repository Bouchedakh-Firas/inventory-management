<template>
  <div class="reports">
    <div class="page-header">
      <h2>{{ t('reports.title') }}</h2>
      <p>{{ t('reports.description') }}</p>
    </div>

    <div v-if="loading" class="loading">{{ t('reports.loading') }}</div>
    <div v-else-if="error" class="error">{{ error }}</div>
    <div v-else>
      <!-- Quarterly Performance -->
      <div class="card">
        <div class="card-header">
          <h3 class="card-title">{{ t('reports.quarterly.title') }}</h3>
        </div>
        <div v-if="quarterlyData.length === 0" class="loading">
          {{ t('reports.noData') }}
        </div>
        <div v-else class="table-container">
          <table class="reports-table">
            <thead>
              <tr>
                <th>{{ t('reports.quarterly.quarter') }}</th>
                <th>{{ t('reports.quarterly.totalOrders') }}</th>
                <th>{{ t('reports.quarterly.totalRevenue') }}</th>
                <th>{{ t('reports.quarterly.avgOrderValue') }}</th>
                <th>{{ t('reports.quarterly.fulfillmentRate') }}</th>
              </tr>
            </thead>
            <tbody>
              <tr v-for="q in quarterlyData" :key="q.quarter">
                <td>
                  <strong>{{ q.quarter }}</strong>
                </td>
                <td>{{ q.total_orders }}</td>
                <td>{{ formatCurrency(q.total_revenue, currentCurrency) }}</td>
                <td>
                  {{ formatCurrency(q.avg_order_value, currentCurrency) }}
                </td>
                <td>
                  <span :class="getFulfillmentClass(q.fulfillment_rate)">
                    {{ q.fulfillment_rate }}%
                  </span>
                </td>
              </tr>
            </tbody>
          </table>
        </div>
      </div>

      <!-- Monthly Trends Chart -->
      <div class="card">
        <div class="card-header">
          <h3 class="card-title">{{ t('reports.monthlyTrend.title') }}</h3>
        </div>
        <div v-if="monthlyRows.length === 0" class="loading">
          {{ t('reports.noData') }}
        </div>
        <div v-else class="chart-container">
          <div class="bar-chart">
            <div v-for="m in monthlyRows" :key="m.month" class="bar-wrapper">
              <div class="bar-container">
                <div
                  class="bar"
                  :style="{ height: m.barHeight + 'px' }"
                  :title="m.revenueText"
                ></div>
              </div>
              <div class="bar-label">{{ m.label }}</div>
            </div>
          </div>
        </div>
      </div>

      <!-- Month-over-Month Comparison -->
      <div class="card">
        <div class="card-header">
          <h3 class="card-title">{{ t('reports.monthOverMonth.title') }}</h3>
        </div>
        <div v-if="monthlyRows.length === 0" class="loading">
          {{ t('reports.noData') }}
        </div>
        <div v-else class="table-container">
          <table class="reports-table">
            <thead>
              <tr>
                <th>{{ t('reports.monthOverMonth.month') }}</th>
                <th>{{ t('reports.monthOverMonth.orders') }}</th>
                <th>{{ t('reports.monthOverMonth.revenue') }}</th>
                <th>{{ t('reports.monthOverMonth.change') }}</th>
                <th>{{ t('reports.monthOverMonth.growthRate') }}</th>
              </tr>
            </thead>
            <tbody>
              <tr v-for="m in monthlyRows" :key="m.month">
                <td>
                  <strong>{{ m.label }}</strong>
                </td>
                <td>{{ m.order_count }}</td>
                <td>{{ m.revenueText }}</td>
                <td>
                  <span v-if="m.change !== null" :class="m.changeClass">{{
                    m.change
                  }}</span>
                  <span v-else>-</span>
                </td>
                <td>
                  <span v-if="m.growthRate !== null" :class="m.changeClass">{{
                    m.growthRate
                  }}</span>
                  <span v-else>-</span>
                </td>
              </tr>
            </tbody>
          </table>
        </div>
      </div>

      <!-- Summary Stats -->
      <div class="stats-grid">
        <div class="stat-card">
          <div class="stat-label">{{ t('reports.summary.totalRevenue') }}</div>
          <div class="stat-value">
            {{ formatCurrency(totalRevenue, currentCurrency) }}
          </div>
        </div>
        <div class="stat-card">
          <div class="stat-label">
            {{ t('reports.summary.avgMonthlyRevenue') }}
          </div>
          <div class="stat-value">
            {{ formatCurrency(avgMonthlyRevenue, currentCurrency) }}
          </div>
        </div>
        <div class="stat-card">
          <div class="stat-label">{{ t('reports.summary.totalOrders') }}</div>
          <div class="stat-value">{{ totalOrders }}</div>
        </div>
        <div class="stat-card">
          <div class="stat-label">{{ t('reports.summary.bestQuarter') }}</div>
          <div class="stat-value">{{ bestQuarter }}</div>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
import { ref, computed, watch, onMounted } from 'vue'
import { api } from '../api'
import { useFilters } from '../composables/useFilters'
import { useI18n } from '../composables/useI18n'
import { formatCurrency } from '../utils/currency'

export default {
  name: 'Reports',
  setup() {
    const {
      selectedPeriod,
      selectedLocation,
      selectedCategory,
      selectedStatus,
      getCurrentFilters,
    } = useFilters()
    const { t, currentCurrency, currentLocale } = useI18n()

    const loading = ref(true)
    const error = ref(null)
    const quarterlyData = ref([])
    const monthlyData = ref([])

    const loadData = async () => {
      loading.value = true
      error.value = null
      try {
        const filters = getCurrentFilters()
        const [quarterly, monthly] = await Promise.all([
          api.getQuarterlyReports(filters),
          api.getMonthlyTrends(filters),
        ])
        quarterlyData.value = quarterly
        monthlyData.value = monthly
      } catch (err) {
        error.value = t('reports.loadError', { message: err.message })
      } finally {
        loading.value = false
      }
    }

    const totalRevenue = computed(() =>
      monthlyData.value.reduce((sum, m) => sum + m.revenue, 0),
    )

    const avgMonthlyRevenue = computed(() =>
      monthlyData.value.length > 0
        ? totalRevenue.value / monthlyData.value.length
        : 0,
    )

    const totalOrders = computed(() =>
      monthlyData.value.reduce((sum, m) => sum + m.order_count, 0),
    )

    const bestQuarter = computed(() => {
      let best = null
      for (const q of quarterlyData.value) {
        if (best === null || q.total_revenue > best.total_revenue) best = q
      }
      return best && best.total_revenue > 0
        ? best.quarter
        : t('reports.notAvailable')
    })

    const maxRevenue = computed(() =>
      monthlyData.value.reduce(
        (max, m) => (m.revenue > max ? m.revenue : max),
        0,
      ),
    )

    // Convert YYYY-MM to a locale-aware label; fall back to the raw string
    const formatMonth = (monthStr) => {
      const [year, month] = String(monthStr).split('-').map(Number)
      const date = new Date(year, month - 1, 1)
      if (isNaN(date.getTime())) return monthStr
      return date.toLocaleDateString(
        currentLocale.value === 'ja' ? 'ja-JP' : 'en-US',
        {
          year: 'numeric',
          month: 'short',
        },
      )
    }

    // Per-month derived values, computed once using the previous element
    const monthlyRows = computed(() =>
      monthlyData.value.map((m, i, arr) => {
        const row = {
          ...m,
          label: formatMonth(m.month),
          revenueText: formatCurrency(m.revenue, currentCurrency.value),
          barHeight: maxRevenue.value
            ? (m.revenue / maxRevenue.value) * 200
            : 0,
          change: null,
          changeClass: '',
          growthRate: null,
        }
        if (i > 0) {
          const previous = arr[i - 1].revenue
          const diff = m.revenue - previous
          if (diff > 0) {
            row.change =
              '+' + formatCurrency(Math.abs(diff), currentCurrency.value)
            row.changeClass = 'positive-change'
          } else if (diff < 0) {
            row.change =
              '-' + formatCurrency(Math.abs(diff), currentCurrency.value)
            row.changeClass = 'negative-change'
          } else {
            row.change = formatCurrency(0, currentCurrency.value)
          }
          if (previous === 0) {
            row.growthRate = t('reports.notAvailable')
          } else {
            const rate = (diff / previous) * 100
            row.growthRate = (rate > 0 ? '+' : '') + rate.toFixed(1) + '%'
          }
        }
        return row
      }),
    )

    const getFulfillmentClass = (rate) => {
      if (rate >= 90) return 'badge success'
      if (rate >= 75) return 'badge warning'
      return 'badge danger'
    }

    watch(
      [selectedPeriod, selectedLocation, selectedCategory, selectedStatus],
      loadData,
    )

    onMounted(() => {
      loadData()
    })

    return {
      t,
      currentCurrency,
      formatCurrency,
      loading,
      error,
      quarterlyData,
      monthlyRows,
      totalRevenue,
      avgMonthlyRevenue,
      totalOrders,
      bestQuarter,
      getFulfillmentClass,
    }
  },
}
</script>

<style scoped>
.reports {
  padding: 0;
}

.card-title {
  margin: 0;
}

.reports-table {
  width: 100%;
  border-collapse: collapse;
}

.reports-table th {
  background: var(--color-row-hover);
  padding: 0.75rem;
  text-align: left;
  font-weight: 600;
  color: var(--color-text-muted);
  border-bottom: 2px solid var(--color-border);
}

.reports-table td {
  padding: 0.75rem;
  border-bottom: 1px solid var(--color-border);
}

.reports-table tr:hover {
  background: var(--color-row-hover);
}

.chart-container {
  padding: 2rem 1rem;
  min-height: 300px;
}

.bar-chart {
  display: flex;
  align-items: flex-end;
  justify-content: space-around;
  height: 250px;
  gap: 0.5rem;
}

.bar-wrapper {
  display: flex;
  flex-direction: column;
  align-items: center;
  flex: 1;
  max-width: 80px;
}

.bar-container {
  height: 200px;
  display: flex;
  align-items: flex-end;
  width: 100%;
}

.bar {
  width: 100%;
  background: var(--color-info);
  border-radius: var(--radius-control) var(--radius-control) 0 0;
  transition: all 0.3s;
  cursor: pointer;
}

.bar:hover {
  background: var(--color-accent);
}

.bar-label {
  margin-top: 0.5rem;
  font-size: 0.75rem;
  color: var(--color-text-muted);
  text-align: center;
  transform: rotate(-45deg);
  white-space: nowrap;
  margin-top: 1.5rem;
}

.stats-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
  gap: 1rem;
  margin-top: 1.5rem;
}

.stat-card {
  background: var(--color-surface);
  border-radius: var(--radius-card);
  padding: var(--space-4);
  border: 1px solid var(--color-border);
  box-shadow: var(--shadow-card);
  border-left: 4px solid var(--color-accent);
}

.stat-label {
  font-size: 0.875rem;
  color: var(--color-text-muted);
  margin-bottom: 0.5rem;
}

.stat-value {
  font-size: 1.875rem;
  font-weight: 700;
  font-variant-numeric: tabular-nums;
  color: var(--color-text-strong);
}

.badge {
  padding: 0.25rem 0.75rem;
  border-radius: 9999px;
  font-size: 0.875rem;
  font-weight: 500;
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

.positive-change {
  color: var(--color-success-text);
  font-weight: 600;
}

.negative-change {
  color: var(--color-danger-text);
  font-weight: 600;
}

.loading {
  text-align: center;
  padding: 3rem;
  color: var(--color-text-muted);
}

.error {
  background: var(--color-danger-tint);
  color: var(--color-danger-text);
  padding: 1rem;
  border-radius: var(--radius-card);
  margin: 1rem 0;
}
</style>
