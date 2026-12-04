import { createRouter, createWebHashHistory } from 'vue-router'

import HomeView from '../views/HomeView.vue'
import VeiculosView from '../views/VeiculosView.vue'
import PecasView from '../views/PecasView.vue'
import ProdutosView from '../views/ProdutosView.vue'
import ConhecimentoView from '../views/ConhecimentoView.vue'
import FeedbacksView from '../views/FeedbacksView.vue'
import ContatoView from '../views/ContatoView.vue'

const routes = [
  { path: '/', name: 'inicio', component: HomeView },
  { path: '/veiculos', name: 'veiculos', component: VeiculosView },
  { path: '/pecas', name: 'pecas', component: PecasView },
  { path: '/produtos', name: 'produtos', component: ProdutosView },
  { path: '/conhecimento', name: 'conhecimento', component: ConhecimentoView },
  { path: '/feedbacks', name: 'feedbacks', component: FeedbacksView },
  { path: '/contato', name: 'contato', component: ContatoView },
]

const router = createRouter({
  history: createWebHashHistory(import.meta.env.BASE_URL),
  routes,
})

export default router
