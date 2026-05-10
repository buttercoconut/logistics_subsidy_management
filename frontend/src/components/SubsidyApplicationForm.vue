<template>
  <div class="subsidy-application-form">
    <h2>보조금 신청</h2>
    <form @submit.prevent="submitForm">
      <div class="form-group">
        <label for="companyId">기업 ID</label>
        <input v-model="form.companyId" type="number" id="companyId" required />
      </div>
      <div class="form-group">
        <label for="amount">금액</label>
        <input v-model="form.amount" type="number" step="0.01" id="amount" required />
      </div>
      <div class="form-group">
        <label for="description">설명</label>
        <textarea v-model="form.description" id="description" required></textarea>
      </div>
      <button type="submit">제출</button>
    </form>
  </div>
</template>

<script setup lang="ts">
import { reactive } from 'vue';
import axios from 'axios';

const form = reactive({
  companyId: 0,
  amount: 0,
  description: '',
});

async function submitForm() {
  try {
    const response = await axios.post('/api/subsidy-applications/', {
      company_id: form.companyId,
      amount: form.amount,
      description: form.description,
    });
    console.log('응답:', response.data);
    alert('보조금 신청이 제출되었습니다.');
  } catch (error) {
    console.error('에러:', error);
    alert('제출 중 오류가 발생했습니다.');
  }
}
</script>

<style scoped>
.subsidy-application-form {
  max-width: 600px;
  margin: 0 auto;
}
.form-group {
  margin-bottom: 1rem;
}
label {
  display: block;
  margin-bottom: 0.5rem;
}
input, textarea {
  width: 100%;
  padding: 0.5rem;
  border: 1px solid #ccc;
  border-radius: 4px;
}
button {
  padding: 0.75rem 1.5rem;
  background-color: #42b983;
  color: white;
  border: none;
  border-radius: 4px;
  cursor: pointer;
}
button:hover {
  background-color: #369870;
}
</style>
