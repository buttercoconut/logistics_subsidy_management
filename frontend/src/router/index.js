// router index.js (for compatibility)
import { createRouter, createWebHistory } from 'vue-router';
import SubsidyApplicationForm from '../components/SubsidyApplicationForm.vue';

const routes = [
  { path: '/', component: SubsidyApplicationForm },
];

const router = createRouter({
  history: createWebHistory(),
  routes,
});

export default router;
