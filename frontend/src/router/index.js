import { createRouter, createWebHistory } from 'vue-router'
import IdentifyView from '../views/IdentifyView.vue'
import ContactView from '../views/ContactView.vue'

const routes = [
  { path: '/', redirect: '/identify' },
  { path: '/identify', name: 'Identify', component: IdentifyView },
  { path: '/contact', name: 'Contact', component: ContactView },
]

const router = createRouter({
  history: createWebHistory(),
  routes,
})

export default router
