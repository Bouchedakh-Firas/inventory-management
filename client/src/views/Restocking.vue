<template>
  <div class="restocking">
    <div class="page-header">
      <h2>Restocking</h2>
      <p>Set a budget to see recommended items to restock based on forecasted demand.</p>
    </div>

    <div class="card budget-card">
      <div class="budget-row">
        <label for="budget-slider" class="budget-label">Budget</label>
        <span class="budget-value">{{ formatCurrency(budget) }}</span>
      </div>
      <input
        id="budget-slider"
        v-model.number="budget"
        type="range"
        min="0"
        max="100000"
        step="500"
        class="budget-slider"
      />
      <div class="budget-scale">
        <span>{{ formatCurrency(0) }}</span>
        <span>{{ formatCurrency(100000) }}</span>
      </div>
    </div>

    <div class="summary-row">
      <div class="summary-item">
        <div class="summary-label">Budget</div>
        <div class="summary-value">{{ formatCurrency(budget) }}</div>
      </div>
      <div class="summary-item">
        <div class="summary-label">Total spend</div>
        <div class="summary-value">{{ formatCurrency(totalSpend) }}</div>
      </div>
      <div class="summary-item">
        <div class="summary-label">Remaining</div>
        <div class="summary-value">{{ formatCurrency(remaining) }}</div>
      </div>
    </div>

    <div v-if="orderSuccess" class="notice success-notice">
      <div>
        Order <strong>{{ orderSuccess.order_number }}</strong> submitted. Expected delivery:
        <strong>{{ formatDate(orderSuccess.expected_delivery) }}</strong>.
      </div>
      <router-link to="/orders" class="view-orders-link">View in Orders</router-link>
    </div>
    <div v-if="orderError" class="notice error-notice">{{ orderError }}</div>

    <div class="card">
      <div class="card-header">
        <h3 class="card-title">Recommended Items ({{ items.length }})</h3>
        <button
          type="button"
          class="place-order-btn"
          :disabled="!canPlaceOrder"
          @click="placeOrder"
        >
          {{ submitting ? 'Submitting...' : 'Place Order' }}
        </button>
      </div>

      <div v-if="loading" class="loading">Loading recommendations...</div>
      <div v-else-if="error" class="error">{{ error }}</div>
      <div v-else-if="items.length === 0" class="empty">
        No forecast items exceed current stock within this budget.
      </div>
      <div v-else class="table-container">
        <table class="restock-table">
          <thead>
            <tr>
              <th>SKU</th>
              <th>Name</th>
              <th>Category</th>
              <th>Warehouse</th>
              <th class="num">On hand</th>
              <th class="num">Forecast</th>
              <th class="num">Order qty</th>
              <th class="num">Unit cost</th>
              <th class="num">Line total</th>
              <th class="num">Lead time (days)</th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="item in items" :key="item.sku">
              <td><strong>{{ item.sku }}</strong></td>
              <td>{{ item.name }}</td>
              <td>{{ item.category }}</td>
              <td>{{ item.warehouse }}</td>
              <td class="num">{{ formatNumber(item.quantity_on_hand) }}</td>
              <td class="num">{{ formatNumber(item.forecasted_demand) }}</td>
              <td class="num"><strong>{{ formatNumber(item.quantity) }}</strong></td>
              <td class="num">{{ formatCurrency(item.unit_cost) }}</td>
              <td class="num"><strong>{{ formatCurrency(item.total_cost) }}</strong></td>
              <td class="num">{{ formatNumber(item.lead_time_days) }}</td>
            </tr>
          </tbody>
        </table>
      </div>
    </div>
  </div>
</template>

<script>
import { ref, computed, watch, onMounted, onBeforeUnmount } from 'vue'
import { api } from '../api'

export default {
  name: 'Restocking',
  setup() {
    const budget = ref(25000)
    const items = ref([])
    const totalSpend = ref(0)
    const remaining = ref(0)
    const loading = ref(true)
    const error = ref(null)
    const submitting = ref(false)
    const orderSuccess = ref(null)
    const orderError = ref(null)

    let debounceTimer = null
    let requestId = 0

    const toNumber = (value) => {
      const n = Number(value)
      return Number.isFinite(n) ? n : 0
    }

    const formatCurrency = (value) =>
      toNumber(value).toLocaleString('en-US', { style: 'currency', currency: 'USD' })

    const formatNumber = (value) => toNumber(value).toLocaleString('en-US')

    const formatDate = (value) => {
      const d = new Date(value)
      if (isNaN(d.getTime())) return 'N/A'
      return d.toLocaleDateString('en-US', { year: 'numeric', month: 'short', day: 'numeric' })
    }

    const canPlaceOrder = computed(
      () => items.value.length > 0 && !loading.value && !submitting.value
    )

    const loadRecommendations = async () => {
      const id = ++requestId
      try {
        loading.value = true
        error.value = null
        const data = await api.getRestockingRecommendations(budget.value)
        if (id !== requestId) return // stale response
        items.value = Array.isArray(data.items) ? data.items : []
        totalSpend.value = toNumber(data.total_spend)
        remaining.value = toNumber(data.remaining_budget)
      } catch (err) {
        if (id !== requestId) return
        items.value = []
        error.value = 'Failed to load recommendations: ' + (err.response?.data?.detail || err.message)
      } finally {
        if (id === requestId) loading.value = false
      }
    }

    // Debounce fetches while the slider is being dragged
    watch(budget, () => {
      clearTimeout(debounceTimer)
      debounceTimer = setTimeout(loadRecommendations, 300)
    })

    const placeOrder = async () => {
      if (!canPlaceOrder.value) return
      submitting.value = true
      orderError.value = null
      orderSuccess.value = null
      try {
        const payload = items.value.map(i => ({ sku: i.sku, quantity: i.quantity }))
        orderSuccess.value = await api.createRestockingOrder(payload)
        await loadRecommendations()
      } catch (err) {
        orderError.value = err.response?.data?.detail || err.message || 'Failed to place order'
      } finally {
        submitting.value = false
      }
    }

    onMounted(loadRecommendations)
    onBeforeUnmount(() => clearTimeout(debounceTimer))

    return {
      budget,
      items,
      totalSpend,
      remaining,
      loading,
      error,
      submitting,
      orderSuccess,
      orderError,
      canPlaceOrder,
      formatCurrency,
      formatNumber,
      formatDate,
      placeOrder
    }
  }
}
</script>

<style scoped>
.budget-card {
  padding: 1.25rem 1.5rem;
  margin-bottom: 1.5rem;
}

.budget-row {
  display: flex;
  justify-content: space-between;
  align-items: baseline;
  margin-bottom: 0.75rem;
}

.budget-label {
  font-size: 0.875rem;
  font-weight: 600;
  color: var(--color-text-muted);
  text-transform: uppercase;
  letter-spacing: 0.05em;
}

.budget-value {
  font-size: 1.5rem;
  font-weight: 700;
  color: var(--color-text-strong);
}

.budget-slider {
  width: 100%;
  accent-color: var(--color-accent);
}

.budget-scale {
  display: flex;
  justify-content: space-between;
  font-size: 0.75rem;
  color: var(--color-text-muted);
  margin-top: 0.25rem;
}

.summary-row {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 1rem;
  margin-bottom: 1.5rem;
}

.summary-item {
  background: var(--color-surface);
  border: 1px solid var(--color-border);
  border-radius: var(--radius-card);
  padding: 1rem 1.25rem;
}

.summary-label {
  font-size: 0.75rem;
  font-weight: 600;
  color: var(--color-text-muted);
  text-transform: uppercase;
  letter-spacing: 0.05em;
  margin-bottom: 0.25rem;
}

.summary-value {
  font-size: 1.25rem;
  font-weight: 700;
  color: var(--color-text-strong);
}

.notice {
  padding: 0.75rem 1rem;
  border-radius: var(--radius-card);
  margin-bottom: 1rem;
  font-size: 0.875rem;
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 1rem;
}

.success-notice {
  background: var(--color-success-tint);
  border: 1px solid var(--color-success);
  color: var(--color-success-text);
}

.error-notice {
  background: var(--color-danger-tint);
  border: 1px solid var(--color-danger);
  color: var(--color-danger-text);
}

.view-orders-link {
  color: var(--color-text-strong);
  font-weight: 600;
  text-decoration: underline;
  white-space: nowrap;
}

.place-order-btn {
  background: var(--color-accent);
  color: var(--color-accent-on);
  border: none;
  border-radius: var(--radius-control);
  padding: 0.5rem 1.25rem;
  font-size: 0.875rem;
  font-weight: 600;
  cursor: pointer;
}

.place-order-btn:hover:not(:disabled) {
  background: var(--color-accent-hover);
}

.place-order-btn:disabled {
  background: var(--color-border-strong);
  cursor: not-allowed;
}

.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.empty {
  padding: 2rem;
  text-align: center;
  color: var(--color-text-muted);
}

.restock-table {
  width: 100%;
}

.restock-table th.num,
.restock-table td.num {
  text-align: right;
}
</style>
